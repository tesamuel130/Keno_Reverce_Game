#!/usr/bin/env python3
"""
Force Specific Winner - Aggressive Configuration
Ensures the chosen runner ALWAYS wins by using extreme settings
"""

import json
import os
import shutil
import re
from datetime import datetime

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

def backup_config(config_file):
    """Backup a configuration file"""
    if os.path.exists(config_file):
        backup_name = f"{config_file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shutil.copy2(config_file, backup_name)
        print(f"* Backed up: {config_file}")

def force_winner_aggressive(winner_number):
    """Force a specific runner to win using extreme settings"""
    
    print(f"FORCING RUNNER #{winner_number} TO WIN (AGGRESSIVE MODE)")
    print("=" * 60)
    print("Using extreme settings to guarantee winner...")
    
    try:
        backup_config("config.BernieSimulator.DD.json")
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Extreme winner configurations
        if winner_number == 1:
            # Runner #1 - Absolutely dominant
            fast_speed = 0.99
            slow_speed = 0.20
            swop_threshold = 0.0001
            start_spread = 0.01
            racing_line = [1.0] * 16  # Maximum dominance throughout
            
        elif winner_number == 2:
            # Runner #2 - Guaranteed comeback
            fast_speed = 0.95
            slow_speed = 0.25
            swop_threshold = 1.0
            start_spread = 0.15
            # Extreme comeback pattern
            racing_line = [0.05, 0.05, 0.1, 0.15, 0.25, 0.4, 0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 3:
            # Runner #3 - Dramatic late surge
            fast_speed = 0.93
            slow_speed = 0.28
            swop_threshold = 2.0
            start_spread = 0.2
            # Extreme late surge pattern
            racing_line = [0.02, 0.02, 0.05, 0.05, 0.1, 0.15, 0.25, 0.4, 0.7, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 4:
            # Runner #4 - Mid-race takeover
            fast_speed = 0.94
            slow_speed = 0.26
            swop_threshold = 1.5
            start_spread = 0.18
            racing_line = [0.1, 0.2, 0.4, 0.6, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 5:
            # Runner #5 - Early leader
            fast_speed = 0.96
            slow_speed = 0.24
            swop_threshold = 0.5
            start_spread = 0.12
            racing_line = [0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 6:
            # Runner #6 - Steady progression
            fast_speed = 0.92
            slow_speed = 0.30
            swop_threshold = 3.0
            start_spread = 0.25
            racing_line = [0.15, 0.25, 0.35, 0.5, 0.65, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 7:
            # Runner #7 - Late charger
            fast_speed = 0.91
            slow_speed = 0.32
            swop_threshold = 4.0
            start_spread = 0.3
            racing_line = [0.1, 0.1, 0.15, 0.2, 0.3, 0.45, 0.65, 0.85, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 8:
            # Runner #8 - Wire-to-wire surprise
            fast_speed = 0.90
            slow_speed = 0.35
            swop_threshold = 5.0
            start_spread = 0.35
            racing_line = [0.05, 0.1, 0.2, 0.35, 0.55, 0.75, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        else:
            print(f"ERROR: Winner number must be 1-8, got {winner_number}")
            return False
        
        # Apply extreme settings to all distances
        for distance in ["800", "1000", "1400", "1600", "2000"]:
            if distance in config:
                config[distance]["FinishSpeedFastFinisher"] = fast_speed
                config[distance]["FinishSpeedSlowFinisher"] = slow_speed
                config[distance]["SwopThreshold"] = swop_threshold
                config[distance]["StartSpread"] = start_spread
                config[distance]["RacingLine"] = racing_line
                
                # Additional extreme settings
                config[distance]["MaximumSwopDuration"] = 20
                config[distance]["MinimumSwopDuration"] = 5
                config[distance]["MinimumSwopDistance"] = 0.9
                config[distance]["GeneralCurveSize"] = 5.0
                config[distance]["MaxDepthChange"] = 0.0001
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        print(f"* Extreme settings applied for Runner #{winner_number}")
        
        # Update demo configuration
        backup_config("config.Demo.json")
        demo_config = load_json_with_comments("config.Demo.json")
        
        demo_config["DemoGameNumber"] = 1000 + winner_number * 1000  # 2000, 3000, 4000, etc.
        demo_config["DemoEventIntervalMin"] = 1  # Faster races for testing
        demo_config["DemoMessageText"] = f"FORCED WINNER: RUNNER #{winner_number} - GAME #{demo_config['DemoGameNumber']} - EXTREME MODE"
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print(f"* Demo configured for Runner #{winner_number} dominance")
        
        return True
        
    except Exception as e:
        print(f"ERROR forcing winner: {e}")
        return False

def test_current_settings():
    """Analyze current settings to see why Runner #6 is winning"""
    
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        demo_config = load_json_with_comments("config.Demo.json")
        
        print("CURRENT SETTINGS ANALYSIS:")
        print("=" * 50)
        
        game_number = demo_config.get("DemoGameNumber", "Unknown")
        print(f"Game Number: {game_number}")
        
        if "1000" in config:
            settings = config["1000"]
            print(f"\n1000m Race Settings:")
            print(f"  Fast Finisher Speed: {settings.get('FinishSpeedFastFinisher', 'N/A')}")
            print(f"  Slow Finisher Speed: {settings.get('FinishSpeedSlowFinisher', 'N/A')}")
            print(f"  Swop Threshold: {settings.get('SwopThreshold', 'N/A')}")
            print(f"  Start Spread: {settings.get('StartSpread', 'N/A')}")
            
            racing_line = settings.get('RacingLine', [])
            print(f"  Racing Line (first 8): {racing_line[:8]}")
            print(f"  Racing Line (last 8): {racing_line[-8:]}")
            
            print(f"\nPROBLEM ANALYSIS:")
            fast_speed = settings.get('FinishSpeedFastFinisher', 0)
            slow_speed = settings.get('FinishSpeedSlowFinisher', 0)
            
            if fast_speed - slow_speed < 0.3:
                print("  * Speed difference too small - races too competitive")
            
            if settings.get('SwopThreshold', 0) > 3:
                print("  * Swop threshold too high - too many position changes")
            
            if max(racing_line[:4]) > 0.2:
                print("  * Racing line starts too high - intended winner not staying back enough")
            
            print(f"\nRECOMMENDATION:")
            print(f"  Use aggressive mode to force specific winner")
        
    except Exception as e:
        print(f"ERROR analyzing settings: {e}")

def quick_fix_runner_2():
    """Quick fix to make Runner #2 win consistently"""
    
    print("QUICK FIX: MAKING RUNNER #2 WIN CONSISTENTLY")
    print("=" * 50)
    
    return force_winner_aggressive(2)

def quick_fix_runner_3():
    """Quick fix to make Runner #3 win consistently"""
    
    print("QUICK FIX: MAKING RUNNER #3 WIN CONSISTENTLY") 
    print("=" * 50)
    
    return force_winner_aggressive(3)

def main():
    print("Force Specific Winner - Aggressive Mode")
    print("=" * 60)
    print("Guarantee that your chosen runner wins every race")
    print()
    
    while True:
        print("AGGRESSIVE WINNER CONTROL:")
        print("1. Force Runner #1 to win (Dominant)")
        print("2. Force Runner #2 to win (Comeback) - FIX CURRENT ISSUE")
        print("3. Force Runner #3 to win (Late Surge) - FIX CURRENT ISSUE") 
        print("4. Force Runner #4 to win (Mid-race)")
        print("5. Force Runner #5 to win (Early Leader)")
        print("6. Force Runner #6 to win (Current Winner)")
        print("7. Force Runner #7 to win (Late Charger)")
        print("8. Force Runner #8 to win (Surprise)")
        print("9. Analyze current settings")
        print("10. Quick fix Runner #2 (Recommended)")
        print("11. Quick fix Runner #3 (Recommended)")
        print("12. Exit")
        
        choice = input("\nEnter your choice (1-12): ").strip()
        
        if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            winner = int(choice)
            
            print(f"\nForcing Runner #{winner} to win with extreme settings...")
            
            if force_winner_aggressive(winner):
                print(f"\nSUCCESS! Runner #{winner} is now forced to win")
                print("* Extreme speed differences applied")
                print("* Optimized racing line configured")
                print("* Minimal position swapping")
                print("* Start VSEKiron.exe to test")
                
                if winner == 2:
                    print("\nRunner #2 should now win with dramatic comebacks!")
                elif winner == 3:
                    print("\nRunner #3 should now win with late surges!")
                    
            else:
                print(f"\nFailed to force Runner #{winner}")
        
        elif choice == "9":
            test_current_settings()
        
        elif choice == "10":
            if quick_fix_runner_2():
                print("\nSUCCESS! Runner #2 is now configured to win consistently")
                print("* Extreme comeback pattern applied")
                print("* Runner #2 will start slow and surge to victory")
                print("* Start VSEKiron.exe to see Runner #2 win!")
            else:
                print("\nFailed to fix Runner #2")
        
        elif choice == "11":
            if quick_fix_runner_3():
                print("\nSUCCESS! Runner #3 is now configured to win consistently")
                print("* Extreme late surge pattern applied") 
                print("* Runner #3 will make dramatic final charges")
                print("* Start VSEKiron.exe to see Runner #3 win!")
            else:
                print("\nFailed to fix Runner #3")
        
        elif choice == "12":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-12")
        
        print()

if __name__ == "__main__":
    main()
