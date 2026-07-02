# Karabiner-Elements Setup & Configuration Guide

This directory contains the custom keyboard remapping configuration (`karabiner.json`) for Karabiner-Elements. 
This document is intended for developers or AI assistants to easily replicate the setup on a new MacBook and understand the basic structure of the custom mappings.

## 📁 Files
- `karabiner.json`: The core configuration file containing all profiles, complex modifications, and variable toggles.

## 🚀 Setup Instructions for a New MacBook

To apply this configuration to another Mac, follow these steps:

### 1. Install Karabiner-Elements
Download and install Karabiner-Elements from the [official website](https://karabiner-elements.pqrs.org/).

### 2. Initialize Configuration Directory
Launch Karabiner-Elements at least once on the new Mac. 
This ensures that the application automatically generates the required configuration directory at:
```bash
~/.config/karabiner/
```

### 3. Replace the Configuration File
Copy the `karabiner.json` file from this directory (`Dev/Key Remapping/`) to the target Mac and replace the default configuration file.

**Using Terminal:**
```bash
# Assuming the file is transferred to the Downloads folder
cp ~/Downloads/karabiner.json ~/.config/karabiner/karabiner.json
```

**Using Finder:**
1. Press `Cmd + Shift + G` in Finder.
2. Enter `~/.config/karabiner/`.
3. Replace the existing `karabiner.json` with the new file.

### 4. Restart Karabiner-Elements
Open Karabiner-Elements (or restart it if already open). The new key mappings and profiles will be automatically loaded and applied.

---

## ⚙️ Configuration Overview (For AI & Programmers)

This `karabiner.json` utilizes **Complex Modifications** with custom variables to manage different typing modes. 

### Key Custom Modes
The configuration defines custom modes controlled by variables. Some of the known toggles include:
- **`oonishi_mode`**: Toggled via the `F4` key. 
- **`cloud_mode`**: Toggled via the `F3` key.

*Note for AI modifying this file:* 
When adding new rules or modes, use the `conditions` array with `variable_if` or `variable_unless` to restrict key mappings to specific active modes. This allows for modal text input and advanced custom layer management without conflicting with default macOS shortcuts.
