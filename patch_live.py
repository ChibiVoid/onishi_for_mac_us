import json
import os

live_path = os.path.expanduser("~/.config/karabiner/karabiner.json")
with open(live_path, "r", encoding="utf-8") as f:
    live_config = json.load(f)

with open("dist/karabiner_onishi_shifted.json", "r", encoding="utf-8") as f:
    onishi_config = json.load(f)

new_rules = onishi_config.get("rules", [])

updated = False
for profile in live_config.get("profiles", []):
    if profile.get("name") == "Onishi Hardcore":
        # Keep any rules that are not from Oonishi, just in case?
        # Actually, the profile only has these rules. We can just replace all rules 
        # or replace only the matching ones. Let's just replace all rules in this profile 
        # that start with "Toggle oonishi_mode", "Toggle cloud_mode", "Cloud mode", "Oonishi Layer" etc.
        # But wait, looking at the rule list, it only has those 6 rules. Let's just replace them all.
        profile["complex_modifications"]["rules"] = new_rules
        updated = True
        print("Updated Onishi Hardcore profile.")

if updated:
    with open(live_path, "w", encoding="utf-8") as f:
        json.dump(live_config, f, indent=4, ensure_ascii=False)
    print("Saved live config.")
else:
    print("Profile not found.")
