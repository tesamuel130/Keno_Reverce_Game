#!/usr/bin/env python3
"""
Quick setup: Make Runner #3 always win
"""

import json
import os
import shutil
from datetime import datetime

def backup_and_modify():
    """Backup and modify configs for Runner #3 to win"""
    
    # Backup original files
    files_to_backup = ["config.BernieSimulator.DD.json", "config.Demo.json"]
    
    for file in files_to_backup:
        if os.path.exists(file):
            backup_name = f"{file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            shutil.copy2(file, backup_name)
            print(f"* Backed up: {file}")
    
    # Modify BernieSimulator for Runner #3 late surge victory
    try:
        with open("config.BernieSimulator.DD.json", 'r') as f:
            config = json.load(f)
        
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
        
        with open("config.BernieSimulator.DD.json", 'w') as f:
            json.dump(config, f, indent=2)
        
        print("* Modified BernieSimulator for Runner #3 late surge wins")
        
    except Exception as e:
        print(f"ERROR modifying BernieSimulator: {e}")
        return False
    
    # Modify Demo config
    try:
        with open("config.Demo.json", 'r') as f:
            demo_config = json.load(f)
        
        demo_config["DemoMode"] = True
        demo_config["DemoGameType"] = "Thoroughbreds"
        demo_config["DemoNumberOfRunners"] = 8
        demo_config["DemoRaceDistance"] = 1000
        demo_config["DemoRandomGameNumber"] = False
        demo_config["DemoGameNumber"] = 3003  # Fixed game number for Runner #3
        demo_config["DemoEventIntervalMin"] = 1  # 1 minute between races
        
        with open("config.Demo.json", 'w') as f:
            json.dump(demo_config, f, indent=2)
        
        print("* Modified Demo config for Runner #3")
        
    except Exception as e:
        print(f"ERROR modifying Demo config: {e}")
        return False
    
    return True

def main():
    print("SETTING RUNNER #3 TO ALWAYS WIN")
    print("=" * 40)
    print("Runner #3 will make dramatic late surge victories!")

    if backup_and_modify():
        print("\nSUCCESS!")
        print("* Runner #3 will now win with late surge victories")
        print("* Game configured for Thoroughbreds, 1000m, 8 runners")
        print("* Fixed game number: 3003")
        print("* Race interval: 1 minute")
        print("* Racing style: Stays back, dramatic late charge to win")
        print("\nStart VSEKiron.exe to see Runner #3's late surges!")
        print("\nOriginal configs backed up with timestamp")
    else:
        print("\nConfiguration failed!")

if __name__ == "__main__":
    main()
