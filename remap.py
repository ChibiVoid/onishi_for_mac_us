import json
import os
import copy

map_dict = {
    # Left Hand Top
    "q": "1", "w": "2", "e": "3", "r": "4", "t": "5",
    # Right Hand Top
    "y": "6", "u": "7", "i": "8", "o": "9", "p": "0",
    "open_bracket": "hyphen",

    # Left Hand Home
    "a": "q", "s": "w", "d": "e", "f": "r", "g": "t",
    # Right Hand Home
    "h": "y", "j": "u", "k": "i", "l": "o", "semicolon": "p", "quote": "open_bracket",
    "close_bracket": "close_bracket",
    "backslash": "backslash",

    # Left Hand Bottom
    "z": "a", "x": "s", "c": "d", "v": "f", "b": "g",
    # Right Hand Bottom
    "n": "h", "m": "j", "comma": "k", "period": "l", "slash": "semicolon",
    "international1": "quote", "non_us_backslash": "quote",

    # Thumb Row -> Physical Bottom Row
    "spacebar": "v",        
    "japanese_eisuu": "c",  
    "left_command": "b",    
    "japanese_kana": "m",   
    "right_command": "n",   
}

new_comma_rule = {
    "type": "basic",
    "from": {
        "key_code": "comma",
        "modifiers": { "optional": ["any"] }
    },
    "to": [ { "key_code": "right_command" } ],
    "to_if_alone": [ { "key_code": "tab" } ],
    "conditions": [ { "name": "oonishi_mode", "type": "variable_if", "value": 1 } ]
}

new_z_rule = {
    "type": "basic",
    "from": {
        "key_code": "z",
        "modifiers": { "optional": ["any"] }
    },
    "to": [ { "key_code": "left_control" } ],
    "conditions": [ { "name": "oonishi_mode", "type": "variable_if", "value": 1 } ]
}

new_x_rule = {
    "type": "basic",
    "from": {
        "key_code": "x",
        "modifiers": { "optional": ["any"] }
    },
    "to": [ { "key_code": "left_option" } ],
    "conditions": [ { "name": "oonishi_mode", "type": "variable_if", "value": 1 } ]
}

def process_manipulators(manipulators, rule_description=""):
    new_manipulators = []
    for m in manipulators:
        if "from" in m and "key_code" in m["from"]:
            original_kc = m["from"]["key_code"]
            m_copy = copy.deepcopy(m)
            
            if original_kc in map_dict:
                m_copy["from"]["key_code"] = map_dict[original_kc]
                
            new_kc = m_copy["from"]["key_code"]
            
            if original_kc == "spacebar" and new_kc == "v":
                new_manipulators.append(m_copy)
                continue
                
            new_manipulators.append(m_copy)
        else:
            new_manipulators.append(copy.deepcopy(m))
            
    return new_manipulators

def process_file(filename, out_filename):
    if not os.path.exists(filename):
        print(f"Skipping {filename}, not found.")
        return
        
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    if "profiles" in data:
        for profile in data["profiles"]:
            if "complex_modifications" in profile and "rules" in profile["complex_modifications"]:
                rules = profile["complex_modifications"]["rules"]
                for rule in rules:
                    if "Oonishi" in rule.get("description", "") or "oonishi" in rule.get("description", "").lower():
                        rule["manipulators"] = process_manipulators(rule.get("manipulators", []), rule.get("description", ""))
                        if "Base Mappings" in rule.get("description", ""):
                            rule["manipulators"].append(new_comma_rule)
                            rule["manipulators"].append(new_z_rule)
                            rule["manipulators"].append(new_x_rule)
                            
    elif "rules" in data:
        rules = data["rules"]
        for rule in rules:
            if "Oonishi" in rule.get("description", "") or "oonishi" in rule.get("description", "").lower():
                rule["manipulators"] = process_manipulators(rule.get("manipulators", []), rule.get("description", ""))
                if "Base Mappings" in rule.get("description", ""):
                    rule["manipulators"].append(new_comma_rule)
                    rule["manipulators"].append(new_z_rule)
                    rule["manipulators"].append(new_x_rule)
                    
    with open(out_filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
    print(f"Processed {filename} -> {out_filename}")

os.makedirs("dist", exist_ok=True)
process_file("karabiner.json", "dist/karabiner_shifted.json")
process_file("karabiner_onishi.json", "dist/karabiner_onishi_shifted.json")

# Automatically copy the generated rule to the Karabiner complex modifications folder
karabiner_assets_dir = os.path.expanduser("~/.config/karabiner/assets/complex_modifications")
try:
    os.makedirs(karabiner_assets_dir, exist_ok=True)
    process_file("karabiner_onishi.json", os.path.join(karabiner_assets_dir, "karabiner_onishi_shifted.json"))
except Exception as e:
    print(f"Warning: Could not copy rules to {karabiner_assets_dir}: {e}")
