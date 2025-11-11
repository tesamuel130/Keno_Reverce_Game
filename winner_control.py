#!/usr/bin/env python3
"""
VSEKiron Winner Control - Master Script
Choose which runner (1, 2, or 3) should win in demo mode
"""

import json
import os
import shutil
import subprocess
import sys
from datetime import datetime

def run_winner_script(winner_number):
    """Run the appropriate winner script"""
    script_name = f"set_winner_{winner_number}.py"
    
    if not os.path.exists(script_name):
        print(f"ERROR: Script not found: {script_name}")
        return False
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print(result.stdout)
            return True
        else:
            print(f"ERROR: Script failed: {result.stderr}")
            return False

    except Exception as e:
        print(f"ERROR running script: {e}")
        return False

def restore_backups():
    """Restore original configuration files"""
    backup_files = [f for f in os.listdir('.') if f.endswith('.backup')]
    
    if not backup_files:
        print("ERROR: No backup files found!")
        return

    print("Available backup files:")
    config_backups = {}
    
    for backup in backup_files:
        config_name = backup.split('.backup_')[0]
        timestamp = backup.split('.backup_')[1]
        
        if config_name not in config_backups:
            config_backups[config_name] = []
        config_backups[config_name].append((timestamp, backup))
    
    # Restore latest backup for each config
    for config_name, backups in config_backups.items():
        # Sort by timestamp and get the latest
        latest_backup = max(backups, key=lambda x: x[0])[1]
        
        try:
            shutil.copy2(latest_backup, config_name)
            print(f"✅ Restored: {config_name} from {latest_backup}")
        except Exception as e:
            print(f"❌ Failed to restore {config_name}: {e}")

def show_current_winner():
    """Show which runner is currently configured to win"""
    try:
        with open("config.BernieSimulator.DD.json", 'r') as f:
            config = json.load(f)
        
        if "1000" in config:
            settings = config["1000"]
            fast_speed = settings.get("FinishSpeedFastFinisher", 0)
            slow_speed = settings.get("FinishSpeedSlowFinisher", 0)
            swop_threshold = settings.get("SwopThreshold", 0)
            racing_line = settings.get("RacingLine", [])
            
            print(f"\n📊 Current Race Configuration:")
            print(f"   Fast Finisher Speed: {fast_speed}")
            print(f"   Slow Finisher Speed: {slow_speed}")
            print(f"   Swop Threshold: {swop_threshold}")
            print(f"   Racing Line (first 8): {racing_line[:8]}")
            
            # Try to determine winner based on configuration
            if fast_speed >= 0.95 and swop_threshold <= 0.01:
                print("🎯 Current Winner: Runner #1 (Dominant from start)")
            elif len(racing_line) >= 10 and racing_line[0] <= 0.2 and racing_line[-1] >= 0.9:
                if racing_line[5] <= 0.5:
                    print("🎯 Current Winner: Runner #3 (Late surge)")
                else:
                    print("🎯 Current Winner: Runner #2 (Comeback)")
            else:
                print("🎯 Current Winner: Unknown/Random")
        
        # Show demo settings
        with open("config.Demo.json", 'r') as f:
            demo_config = json.load(f)
        
        game_number = demo_config.get("DemoGameNumber", "Unknown")
        print(f"   Demo Game Number: {game_number}")
        
    except Exception as e:
        print(f"❌ Error reading current configuration: {e}")

def main():
    print("VSEKiron Winner Control")
    print("=" * 50)
    print("Control which runner wins in demo mode")
    print()

    while True:
        print("Options:")
        print("1. Set Runner #1 to win (Dominant from start)")
        print("2. Set Runner #2 to win (Comeback victories)")
        print("3. Set Runner #3 to win (Late surge victories)")
        print("4. Show current configuration")
        print("5. Restore original settings")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice in ["1", "2", "3"]:
            winner = int(choice)

            print(f"\nSetting Runner #{winner} to win...")

            if winner == 1:
                print("Style: Dominant from start - takes early lead and maintains it")
            elif winner == 2:
                print("Style: Comeback victory - starts slow, builds up, wins at end")
            elif winner == 3:
                print("Style: Late surge - stays back, dramatic charge in final stretch")
            
            confirm = input("Proceed? (y/n): ").strip().lower()
            if confirm == 'y':
                if run_winner_script(winner):
                    print(f"\nRunner #{winner} is now set to win!")
                    print("Start VSEKiron.exe to see the results")
                else:
                    print("\nConfiguration failed!")
            else:
                print("Cancelled")
        
        elif choice == "4":
            show_current_winner()
        
        elif choice == "5":
            print("\nRestoring original settings...")
            confirm = input("This will restore backed up configurations. Proceed? (y/n): ").strip().lower()
            if confirm == 'y':
                restore_backups()
                print("Original settings restored")
            else:
                print("Cancelled")

        elif choice == "6":
            print("\nGoodbye!")
            break

        else:
            print("Invalid choice! Please enter 1-6")
        
        print()

if __name__ == "__main__":
    main()
