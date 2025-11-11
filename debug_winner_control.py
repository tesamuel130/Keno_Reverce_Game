#!/usr/bin/env python3
"""
Debug Mode Winner Control - Live Winner Switching
Change winners instantly while in debug mode
"""

import json
import os
import re
import time

def remove_json_comments(json_string):
    """Remove /* */ style comments from JSON string"""
    json_string = re.sub(r'/\*.*?\*/', '', json_string, flags=re.DOTALL)
    json_string = re.sub(r'//.*', '', json_string)
    return json_string

def load_json_with_comments(filename):
    """Load JSON file that may contain comments"""
    with open(filename, 'r') as f:
        content = f.read()
    clean_content = remove_json_comments(content)
    return json.loads(clean_content)

def save_json_with_formatting(filename, data):
    """Save JSON with proper formatting"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def set_debug_winner(winner_number, style="normal"):
    """Set winner with different racing styles for debug mode"""
    
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        demo_config = load_json_with_comments("config.Demo.json")
        
        # Winner configurations for debug mode
        winner_configs = {
            1: {  # Dominant Leader
                "fast": 0.98, "slow": 0.30, "swop": 0.001, "spread": 0.02,
                "racing_line": [1.0] * 16,
                "game_number": 1001, "style": "Dominant from start"
            },
            2: {  # Comeback Hero
                "fast": 0.92, "slow": 0.38, "swop": 2.0, "spread": 0.25,
                "racing_line": [0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
                "game_number": 2002, "style": "Comeback victory"
            },
            3: {  # Late Surge
                "fast": 0.90, "slow": 0.42, "swop": 4.0, "spread": 0.35,
                "racing_line": [0.05, 0.05, 0.1, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0],
                "game_number": 3003, "style": "Late surge"
            },
            4: {  # Close Finish
                "fast": 0.78, "slow": 0.75, "swop": 8.0, "spread": 0.4,
                "racing_line": [0.3] * 10 + [0.4] * 6,
                "game_number": 4004, "style": "Close finish"
            },
            5: {  # Wire-to-Wire
                "fast": 0.95, "slow": 0.35, "swop": 0.1, "spread": 0.1,
                "racing_line": [0.9] * 8 + [1.0] * 8,
                "game_number": 5005, "style": "Wire-to-wire"
            }
        }
        
        if winner_number not in winner_configs:
            print(f"ERROR: Winner number must be 1-5, got {winner_number}")
            return False
        
        winner_config = winner_configs[winner_number]
        
        # Apply to both 800m and 1000m races
        for distance in ["800", "1000"]:
            if distance in config:
                config[distance]["FinishSpeedFastFinisher"] = winner_config["fast"]
                config[distance]["FinishSpeedSlowFinisher"] = winner_config["slow"]
                config[distance]["SwopThreshold"] = winner_config["swop"]
                config[distance]["StartSpread"] = winner_config["spread"]
                config[distance]["RacingLine"] = winner_config["racing_line"]
        
        # Update demo settings
        demo_config["DemoGameNumber"] = winner_config["game_number"]
        demo_config["DemoEventIntervalMin"] = 2  # Good for debug mode
        
        # Save configurations
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        save_json_with_formatting("config.Demo.json", demo_config)
        
        print(f"SUCCESS: Runner #{winner_number} set to win")
        print(f"Style: {winner_config['style']}")
        print(f"Game Number: {winner_config['game_number']}")
        print("Configuration updated - restart race to see changes")
        
        return True
        
    except Exception as e:
        print(f"ERROR setting winner: {e}")
        return False

def quick_winner_switch():
    """Interactive winner switching for debug mode"""
    
    print("DEBUG MODE - QUICK WINNER CONTROL")
    print("=" * 50)
    print("Switch winners instantly while debugging!")
    print()
    
    while True:
        print("WINNER OPTIONS:")
        print("1. Runner #1 - Dominant Leader (wire-to-wire)")
        print("2. Runner #2 - Comeback Hero (starts slow, wins)")
        print("3. Runner #3 - Late Surge (dramatic finish)")
        print("4. Runner #4 - Close Finish (exciting battle)")
        print("5. Runner #5 - Wire-to-Wire (early lead, maintains)")
        print("6. Show current winner")
        print("7. Exit")
        
        choice = input("\nSelect winner (1-7): ").strip()
        
        if choice in ["1", "2", "3", "4", "5"]:
            winner = int(choice)
            
            print(f"\nSetting Runner #{winner} to win...")
            
            if set_debug_winner(winner):
                print(f"\nRunner #{winner} is now configured to win!")
                print("\nNEXT STEPS:")
                print("1. If game is running: Wait for next race")
                print("2. If game not running: Start VSEKiron.exe")
                print("3. Watch debug UI for real-time race data")
                print("4. Use camera controls to follow the action")
                
                # Ask if user wants to continue switching
                continue_choice = input("\nSwitch another winner? (y/n): ").strip().lower()
                if continue_choice != 'y':
                    break
            else:
                print("Failed to set winner!")
        
        elif choice == "6":
            show_current_winner()
        
        elif choice == "7":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-7")
        
        print()

def show_current_winner():
    """Show which runner is currently configured to win"""
    
    try:
        demo_config = load_json_with_comments("config.Demo.json")
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        game_number = demo_config.get("DemoGameNumber", 0)
        
        # Determine winner from game number
        winner_map = {
            1001: "Runner #1 (Dominant Leader)",
            2002: "Runner #2 (Comeback Hero)", 
            3003: "Runner #3 (Late Surge)",
            4004: "Runner #4 (Close Finish)",
            5005: "Runner #5 (Wire-to-Wire)"
        }
        
        current_winner = winner_map.get(game_number, "Unknown/Custom")
        
        print(f"\nCURRENT WINNER CONFIGURATION:")
        print("=" * 40)
        print(f"Winner: {current_winner}")
        print(f"Game Number: {game_number}")
        
        if "1000" in config:
            settings = config["1000"]
            print(f"Fast Speed: {settings.get('FinishSpeedFastFinisher', 'N/A')}")
            print(f"Slow Speed: {settings.get('FinishSpeedSlowFinisher', 'N/A')}")
            print(f"Swop Threshold: {settings.get('SwopThreshold', 'N/A')}")
        
    except Exception as e:
        print(f"ERROR reading configuration: {e}")

def monitor_races():
    """Monitor race files for changes (advanced debug feature)"""
    
    print("\nRACE MONITOR MODE")
    print("=" * 30)
    print("Monitoring for race changes...")
    print("Press Ctrl+C to stop")
    
    try:
        last_game_number = None
        
        while True:
            try:
                demo_config = load_json_with_comments("config.Demo.json")
                current_game_number = demo_config.get("DemoGameNumber", 0)
                
                if current_game_number != last_game_number:
                    print(f"\n[{time.strftime('%H:%M:%S')}] Game number changed to: {current_game_number}")
                    show_current_winner()
                    last_game_number = current_game_number
                
                time.sleep(2)  # Check every 2 seconds
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Monitor error: {e}")
                time.sleep(5)
                
    except KeyboardInterrupt:
        print("\nMonitoring stopped")

def main():
    print("VSEKiron Debug Winner Control")
    print("=" * 50)
    print("Live winner control for debug mode")
    print()
    
    while True:
        print("DEBUG CONTROL OPTIONS:")
        print("1. Quick winner switch")
        print("2. Show current winner")
        print("3. Monitor races (advanced)")
        print("4. Exit")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "1":
            quick_winner_switch()
        elif choice == "2":
            show_current_winner()
        elif choice == "3":
            monitor_races()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
