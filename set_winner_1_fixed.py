#!/usr/bin/env python3
"""
Quick setup: Make Runner #1 always win (FIXED VERSION)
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
    """Backup and modify configs for Runner #1 to win"""
    
    # Backup original files
    files_to_backup = ["config.BernieSimulator.DD.json", "config.Demo.json"]
    
    for file in files_to_backup:
        backup_config(file)
    
    # Modify BernieSimulator for Runner #1 dominance
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Configure 1000m races for Runner #1 to win
        if "1000" in config:
            config["1000"]["FinishSpeedFastFinisher"] = 0.98  # Very fast winner
            config["1000"]["FinishSpeedSlowFinisher"] = 0.30  # Very slow others
            config["1000"]["SwopThreshold"] = 0.001           # No position swaps
            config["1000"]["StartSpread"] = 0.02              # Very tight start
            config["1000"]["MaximumSwopDuration"] = 10        # Minimal swapping
            config["1000"]["MinimumSwopDuration"] = 5         # Minimal swapping
            # Runner #1 dominates from start to finish
            config["1000"]["RacingLine"] = [1.0] * 16
        
        # Also configure 800m races
        if "800" in config:
            config["800"]["FinishSpeedFastFinisher"] = 0.98
            config["800"]["FinishSpeedSlowFinisher"] = 0.30
            config["800"]["SwopThreshold"] = 0.001
            config["800"]["StartSpread"] = 0.02
            config["800"]["RacingLine"] = [1.0] * 16
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        print("* Modified BernieSimulator for Runner #1 dominance")
        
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
        demo_config["DemoGameNumber"] = 1001  # Fixed game number
        demo_config["DemoEventIntervalMin"] = 1  # 1 minute between races
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print("* Modified Demo config for Runner #1")
        
    except Exception as e:
        print(f"ERROR modifying Demo config: {e}")
        return False
    
    return True

def main():
    print("SETTING RUNNER #1 TO ALWAYS WIN (FIXED VERSION)")
    print("=" * 50)
    
    if backup_and_modify():
        print("\nSUCCESS!")
        print("* Runner #1 will now win every race in demo mode")
        print("* Game configured for Thoroughbreds, 1000m, 8 runners")
        print("* Fixed game number: 1001")
        print("* Race interval: 1 minute")
        print("\nStart VSEKiron.exe to see Runner #1 dominate!")
        print("\nOriginal configs backed up with timestamp")
    else:
        print("\nConfiguration failed!")

if __name__ == "__main__":
    main()
