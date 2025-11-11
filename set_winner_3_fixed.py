#!/usr/bin/env python3
"""
Quick setup: Make Runner #3 always win (FIXED VERSION)
Handles JSON files with comments properly
"""

import json
import os
import shutil
import re
from datetime import datetime

def remove_json_comments(json_string):
    """Remove /* */ style comments from JSON string"""
    # Remove /* ... */ comments
    json_string = re.sub(r'/\*.*?\*/', '', json_string, flags=re.DOTALL)
    # Remove // comments (just in case)
    json_string = re.sub(r'//.*', '', json_string)
    return json_string

def load_json_with_comments(filename):
    """Load JSON file that may contain comments"""
    with open(filename, 'r') as f:
        content = f.read()
    
    # Remove comments
    clean_content = remove_json_comments(content)
    
    # Parse JSON
    return json.loads(clean_content)

def save_json_with_formatting(filename, data):
    """Save JSON with proper formatting"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def backup_config(config_file):
    """Backup a configuration file"""
    if os.path.exists(config_file):
        backup_name = f"{config_file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shutil.copy2(config_file, backup_name)
        print(f"* Backed up: {config_file}")

def backup_and_modify():
    """Backup and modify configs for Runner #3 to win"""
    
    # Backup original files
    files_to_backup = ["config.BernieSimulator.DD.json", "config.Demo.json"]
    
    for file in files_to_backup:
        backup_config(file)
    
    # Modify BernieSimulator for Runner #3 late surge victory
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Configure 1000m races for Runner #3 to win
        if "1000" in config:
            config["1000"]["FinishSpeedFastFinisher"] = 0.90  # Strong but not overwhelming
            config["1000"]["FinishSpeedSlowFinisher"] = 0.42  # Others competitive
            config["1000"]["SwopThreshold"] = 4.0             # More position changes
            config["1000"]["StartSpread"] = 0.35              # Wide spread
            config["1000"]["MaximumSwopDuration"] = 80        # Longer battles
            config["1000"]["MinimumSwopDuration"] = 40        # Extended competition
            # Runner #3 stays back, makes dramatic late surge
            config["1000"]["RacingLine"] = [
                0.05, 0.05, 0.1, 0.1, 0.15, 0.2, 0.3, 0.4, 
                0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
            ]
        
        # Also configure 800m races
        if "800" in config:
            config["800"]["FinishSpeedFastFinisher"] = 0.90
            config["800"]["FinishSpeedSlowFinisher"] = 0.42
            config["800"]["SwopThreshold"] = 4.0
            config["800"]["StartSpread"] = 0.35
            config["800"]["RacingLine"] = [
                0.05, 0.05, 0.1, 0.1, 0.15, 0.2, 0.3, 0.4, 
                0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
            ]
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        print("* Modified BernieSimulator for Runner #3 late surge wins")
        
    except Exception as e:
        print(f"ERROR modifying BernieSimulator: {e}")
        return False
    
    # Modify Demo config
    try:
        demo_config = load_json_with_comments("config.Demo.json")
        
        demo_config["DemoMode"] = True
        demo_config["DemoGameType"] = "Thoroughbreds"
        demo_config["DemoNumberOfRunners"] = 8
        demo_config["DemoRaceDistance"] = 1000
        demo_config["DemoRandomGameNumber"] = False
        demo_config["DemoGameNumber"] = 3003  # Fixed game number for Runner #3
        demo_config["DemoEventIntervalMin"] = 1  # 1 minute between races
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print("* Modified Demo config for Runner #3")
        
    except Exception as e:
        print(f"ERROR modifying Demo config: {e}")
        return False
    
    return True

def main():
    print("SETTING RUNNER #3 TO ALWAYS WIN (FIXED VERSION)")
    print("=" * 50)
    print("Runner #3 will make dramatic late surge victories!")
    
    if backup_and_modify():
        print("\nSUCCESS!")
        print("* Runner #3 will now win with late surge victories")
        print("* Game configured for Thoroughbreds, 1000m, 8 runners")
        print("* Fixed game number: 3003")
        print("* Race interval: 1 minute")
        print("* Racing style: Stays back, dramatic charge in final stretch")
        print("\nStart VSEKiron.exe to see Runner #3's late surges!")
        print("\nOriginal configs backed up with timestamp")
    else:
        print("\nConfiguration failed!")

if __name__ == "__main__":
    main()
