#!/usr/bin/env python3
"""
Quick Fix: Disable Demo Mode Only
Just turns off demo mode without changing other settings
"""

import json
import shutil
from datetime import datetime

def disable_demo_mode():
    """Disable demo mode while keeping other settings"""
    
    print("DISABLING DEMO MODE")
    print("=" * 30)
    
    # Backup current config
    backup_name = f"config.Demo.json.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    shutil.copy2("config.Demo.json", backup_name)
    print(f"* Backed up to: {backup_name}")
    
    # Load current config
    with open("config.Demo.json", "r") as f:
        config = json.load(f)
    
    # Show current status
    current_demo_mode = config.get("DemoMode", False)
    print(f"* Current demo mode: {current_demo_mode}")
    
    if not current_demo_mode:
        print("* Demo mode is already disabled!")
        return True
    
    # Disable demo mode
    config["DemoMode"] = False
    
    # Save updated config
    with open("config.Demo.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print("* Demo mode DISABLED")
    print("* All other settings preserved")
    
    return True

def main():
    print("Quick Demo Mode Disable")
    print("=" * 30)
    print("This will only disable demo mode, keeping all other settings")
    print()
    
    try:
        if disable_demo_mode():
            print("\n✅ SUCCESS!")
            print("Demo mode has been disabled.")
            print("Restart VisionViewer to see the change.")
        else:
            print("\n❌ FAILED!")
            print("Could not disable demo mode.")
            
    except FileNotFoundError:
        print("❌ ERROR: config.Demo.json not found!")
        print("Make sure you're in the correct directory.")
        
    except Exception as e:
        print(f"❌ ERROR: {e}")

if __name__ == "__main__":
    main()
