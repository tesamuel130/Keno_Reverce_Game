#!/usr/bin/env python3
"""
Quick setup: Make Runner #2 always win (FIXED VERSION)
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
    """Backup and modify configs for Runner #2 to win"""
    
    # Backup original files
    files_to_backup = ["config.BernieSimulator.DD.json", "config.Demo.json"]
    
    for file in files_to_backup:
        backup_config(file)
    
    # Modify BernieSimulator for Runner #2 comeback victory
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Configure 1000m races for Runner #2 to win
        if "1000" in config:
            config["1000"]["FinishSpeedFastFinisher"] = 0.92  # Fast but not dominant
            config["1000"]["FinishSpeedSlowFinisher"] = 0.38  # Others slower
            config["1000"]["SwopThreshold"] = 2.0             # Some position changes
            config["1000"]["StartSpread"] = 0.25              # Moderate spread
            config["1000"]["MaximumSwopDuration"] = 60        # Allow some swapping
            config["1000"]["MinimumSwopDuration"] = 30        # Sustained battles
            # Runner #2 starts slow, builds up, wins at the end
            config["1000"]["RacingLine"] = [
                0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 
                0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
            ]
        
        # Also configure 800m races
        if "800" in config:
            config["800"]["FinishSpeedFastFinisher"] = 0.92
            config["800"]["FinishSpeedSlowFinisher"] = 0.38
            config["800"]["SwopThreshold"] = 2.0
            config["800"]["StartSpread"] = 0.25
            config["800"]["RacingLine"] = [
                0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 
                0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0
            ]
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        print("* Modified BernieSimulator for Runner #2 comeback wins")
        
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
        demo_config["DemoGameNumber"] = 2002  # Fixed game number for Runner #2
        demo_config["DemoEventIntervalMin"] = 1  # 1 minute between races
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print("* Modified Demo config for Runner #2")
        
    except Exception as e:
        print(f"ERROR modifying Demo config: {e}")
        print(f"Error details: {str(e)}")
        return False
    
    return True

def main():
    print("SETTING RUNNER #2 TO ALWAYS WIN (FIXED VERSION)")
    print("=" * 50)
    print("Runner #2 will make exciting comeback victories!")
    
    if backup_and_modify():
        print("\nSUCCESS!")
        print("* Runner #2 will now win with comeback victories")
        print("* Game configured for Thoroughbreds, 1000m, 8 runners")
        print("* Fixed game number: 2002")
        print("* Race interval: 1 minute")
        print("* Racing style: Starts slow, builds up, wins at the end")
        print("\nStart VSEKiron.exe to see Runner #2's comebacks!")
        print("\nOriginal configs backed up with timestamp")
    else:
        print("\nConfiguration failed!")

if __name__ == "__main__":
    main()
