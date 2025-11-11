#!/usr/bin/env python3
"""
VSEKiron Debug Mode Controller
Enable and configure debug features for race manipulation and analysis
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

def enable_full_debug_mode():
    """Enable comprehensive debug mode with all features"""
    
    print("ENABLING FULL DEBUG MODE")
    print("=" * 40)
    
    # Backup and modify Debug config
    try:
        backup_config("config.Debug.json")
        debug_config = load_json_with_comments("config.Debug.json")
        
        # Enable all debug features
        debug_config["ShowDebugUI"] = True          # Show debug UI
        debug_config["ShowCameras"] = True          # Show camera controls
        debug_config["FastRaces"] = False           # Keep normal race speed
        debug_config["ShowFPS"] = True              # Show FPS counter
        debug_config["RecordScreen"] = False        # Don't record by default
        debug_config["RecordScreenFrameRate"] = 60  # High quality if recording
        debug_config["StopRecordAfterAllScenariosPlayed"] = True
        
        # Position debug UI in top-left corner
        debug_config["UIScreenPosition"]["x"] = 10
        debug_config["UIScreenPosition"]["y"] = 10
        
        save_json_with_formatting("config.Debug.json", debug_config)
        print("* Debug UI enabled with all features")
        
    except Exception as e:
        print(f"ERROR configuring debug mode: {e}")
        return False
    
    # Enable additional logging and debug features
    try:
        backup_config("config.Demo.json")
        demo_config = load_json_with_comments("config.Demo.json")
        
        # Enable demo mode with debug-friendly settings
        demo_config["DemoMode"] = True
        demo_config["DemoEventIntervalMin"] = 2  # Longer intervals for debugging
        demo_config["DemoRandomGameNumber"] = False  # Fixed numbers for consistency
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print("* Demo mode configured for debugging")
        
    except Exception as e:
        print(f"ERROR configuring demo for debug: {e}")
        return False
    
    return True

def enable_race_recording():
    """Enable screen recording for race analysis"""
    
    try:
        debug_config = load_json_with_comments("config.Debug.json")
        
        debug_config["RecordScreen"] = True
        debug_config["RecordScreenFrameRate"] = 30
        debug_config["StopRecordAfterAllScenariosPlayed"] = True
        
        save_json_with_formatting("config.Debug.json", debug_config)
        print("* Screen recording enabled")
        return True
        
    except Exception as e:
        print(f"ERROR enabling recording: {e}")
        return False

def enable_fast_races():
    """Enable accelerated races for quick testing"""
    
    try:
        debug_config = load_json_with_comments("config.Debug.json")
        debug_config["FastRaces"] = True
        save_json_with_formatting("config.Debug.json", debug_config)
        print("* Fast races enabled")
        return True
        
    except Exception as e:
        print(f"ERROR enabling fast races: {e}")
        return False

def show_debug_status():
    """Show current debug configuration"""
    
    try:
        debug_config = load_json_with_comments("config.Debug.json")
        
        print("\nCURRENT DEBUG CONFIGURATION:")
        print("=" * 40)
        print(f"Debug UI Enabled: {debug_config.get('ShowDebugUI', False)}")
        print(f"Show Cameras: {debug_config.get('ShowCameras', False)}")
        print(f"Fast Races: {debug_config.get('FastRaces', False)}")
        print(f"Show FPS: {debug_config.get('ShowFPS', False)}")
        print(f"Screen Recording: {debug_config.get('RecordScreen', False)}")
        print(f"Recording Frame Rate: {debug_config.get('RecordScreenFrameRate', 30)}")
        
        ui_pos = debug_config.get('UIScreenPosition', {})
        print(f"UI Position: ({ui_pos.get('x', 0)}, {ui_pos.get('y', 0)})")
        
    except Exception as e:
        print(f"ERROR reading debug config: {e}")

def create_debug_winner_combo(winner_number):
    """Create a debug-enabled winner configuration"""
    
    print(f"\nCREATING DEBUG + WINNER #{winner_number} COMBO")
    print("=" * 50)
    
    # Enable debug mode first
    if not enable_full_debug_mode():
        return False
    
    # Configure winner
    try:
        backup_config("config.BernieSimulator.DD.json")
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Configure based on winner
        if winner_number == 1:
            # Dominant winner
            speeds = {"fast": 0.98, "slow": 0.30}
            swop = 0.001
            racing_line = [1.0] * 16
            
        elif winner_number == 2:
            # Comeback winner
            speeds = {"fast": 0.92, "slow": 0.38}
            swop = 2.0
            racing_line = [0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 3:
            # Late surge winner
            speeds = {"fast": 0.90, "slow": 0.42}
            swop = 4.0
            racing_line = [0.05, 0.05, 0.1, 0.1, 0.15, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
        
        # Apply to both 800m and 1000m races
        for distance in ["800", "1000"]:
            if distance in config:
                config[distance]["FinishSpeedFastFinisher"] = speeds["fast"]
                config[distance]["FinishSpeedSlowFinisher"] = speeds["slow"]
                config[distance]["SwopThreshold"] = swop
                config[distance]["RacingLine"] = racing_line
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        print(f"* Runner #{winner_number} configured with debug mode")
        
        # Set demo game number
        demo_config = load_json_with_comments("config.Demo.json")
        demo_config["DemoGameNumber"] = 1000 + winner_number * 1000  # 2000, 3000, 4000
        save_json_with_formatting("config.Demo.json", demo_config)
        
        return True
        
    except Exception as e:
        print(f"ERROR configuring winner: {e}")
        return False

def main():
    print("VSEKiron Debug Mode Controller")
    print("=" * 50)
    
    while True:
        print("\nDEBUG OPTIONS:")
        print("1. Enable full debug mode")
        print("2. Enable screen recording")
        print("3. Enable fast races")
        print("4. Show current debug status")
        print("5. Debug + Winner #1 combo")
        print("6. Debug + Winner #2 combo")
        print("7. Debug + Winner #3 combo")
        print("8. Exit")
        
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == "1":
            if enable_full_debug_mode():
                print("\nSUCCESS! Debug mode fully enabled")
                print("* Debug UI will appear in top-left corner")
                print("* Camera controls available")
                print("* FPS counter enabled")
                print("* Start VSEKiron.exe to see debug interface")
            else:
                print("\nFailed to enable debug mode")
        
        elif choice == "2":
            if enable_race_recording():
                print("\nScreen recording enabled!")
                print("* Races will be recorded automatically")
                print("* Files saved in game directory")
            else:
                print("\nFailed to enable recording")
        
        elif choice == "3":
            if enable_fast_races():
                print("\nFast races enabled!")
                print("* Races will run at accelerated speed")
                print("* Good for quick testing")
            else:
                print("\nFailed to enable fast races")
        
        elif choice == "4":
            show_debug_status()
        
        elif choice in ["5", "6", "7"]:
            winner = int(choice) - 4
            if create_debug_winner_combo(winner):
                print(f"\nSUCCESS! Debug mode + Runner #{winner} configured")
                print("* Debug UI enabled with full features")
                print(f"* Runner #{winner} set to win races")
                print("* Start VSEKiron.exe to see debug interface and controlled races")
            else:
                print(f"\nFailed to configure debug + winner #{winner}")
        
        elif choice == "8":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-8")

if __name__ == "__main__":
    main()
