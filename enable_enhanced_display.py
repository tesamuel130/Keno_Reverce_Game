#!/usr/bin/env python3
"""
VSEKiron Enhanced Display Controller
Enable game numbers, player names, stats, and detailed information in demo mode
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

def enable_enhanced_gui_display():
    """Enable comprehensive GUI display with all information"""
    
    print("ENABLING ENHANCED GUI DISPLAY")
    print("=" * 50)
    
    # Configure main GUI settings
    try:
        backup_config("config.Gui.json")
        gui_config = load_json_with_comments("config.Gui.json")
        
        # Enable full runner names (no truncation)
        gui_config["TruncateRunnerNameLength"] = -1  # Show full names
        
        # Enable all result types
        gui_config["ResultsShowBetsType"] = "Combined"  # Show Win, Place, Combined
        
        # Enable next event information
        gui_config["ResultsScreenShowNextEventInformation"] = True
        
        # Faster GUI transitions for better experience
        gui_config["GuiFadeInTime"] = 0.2
        
        # Enable dynamic loading screens
        gui_config["UseDynamicLoadingScreens"] = True
        
        save_json_with_formatting("config.Gui.json", gui_config)
        print("* Main GUI configured for enhanced display")
        
    except Exception as e:
        print(f"ERROR configuring main GUI: {e}")
        return False
    
    # Configure Thoroughbreds-specific GUI settings
    try:
        backup_config("config.Gui.DD.json")
        dd_gui_config = load_json_with_comments("config.Gui.DD.json")
        
        # Enable secondary silk numbers
        dd_gui_config["ShowSecondarySilkNumbersInUI"] = True
        
        # Set race type text
        dd_gui_config["RaceTypeText"] = "Thoroughbreds"
        
        # Enable all race status features
        dd_gui_config["RaceStatusNumberOfSilksScaled"] = 8  # Show all runners
        dd_gui_config["RaceStatusReverseSilkOrder"] = False  # Leader on left
        
        save_json_with_formatting("config.Gui.DD.json", dd_gui_config)
        print("* Thoroughbreds GUI configured for enhanced display")
        
    except Exception as e:
        print(f"ERROR configuring Thoroughbreds GUI: {e}")
        return False
    
    return True

def enable_enhanced_demo_display():
    """Configure demo mode for maximum information display"""
    
    try:
        backup_config("config.Demo.json")
        demo_config = load_json_with_comments("config.Demo.json")
        
        # Enable enhanced demo features
        demo_config["DemoMode"] = True
        demo_config["DemoTestResultsNextGame"] = True  # Show next game info
        
        # Configure demo message with game info
        demo_config["DemoMessageText"] = "GAME #{} - {} - {} RUNNERS - {}M - TRACK: {}".format(
            demo_config.get("DemoGameNumber", 4000),
            demo_config.get("DemoGameType", "Thoroughbreds"),
            demo_config.get("DemoNumberOfRunners", 8),
            demo_config.get("DemoRaceDistance", 1000),
            demo_config.get("DemoTrack", "PalmRidge_TB")
        )
        
        demo_config["DemoMessageYPosition"] = 50  # Position at top
        demo_config["DemoMessageCycles"] = 10     # Show message longer
        
        # Enable parade runner window for detailed view
        demo_config["DemoUseSingleParadeRunner"] = False  # Show all runners
        
        save_json_with_formatting("config.Demo.json", demo_config)
        print("* Demo mode configured for enhanced information display")
        
    except Exception as e:
        print(f"ERROR configuring demo display: {e}")
        return False
    
    return True

def enable_debug_with_stats():
    """Enable debug mode with comprehensive statistics"""
    
    try:
        backup_config("config.Debug.json")
        debug_config = load_json_with_comments("config.Debug.json")
        
        # Enable all debug features
        debug_config["ShowDebugUI"] = True
        debug_config["ShowCameras"] = True
        debug_config["ShowFPS"] = True
        debug_config["RecordScreen"] = False  # Can be enabled separately
        
        # Position debug UI for better visibility
        debug_config["UIScreenPosition"]["x"] = 10
        debug_config["UIScreenPosition"]["y"] = 10
        
        save_json_with_formatting("config.Debug.json", debug_config)
        print("* Debug mode enabled with statistics display")
        
    except Exception as e:
        print(f"ERROR configuring debug mode: {e}")
        return False
    
    return True

def create_custom_runner_names():
    """Create custom runner names with stats information"""
    
    runner_names = [
        "Thunder Bolt #1",
        "Lightning Strike #2", 
        "Storm Chaser #3",
        "Wind Runner #4",
        "Fire Flash #5",
        "Ice Breaker #6",
        "Star Gazer #7",
        "Moon Walker #8"
    ]
    
    print("* Custom runner names configured:")
    for i, name in enumerate(runner_names, 1):
        print(f"  Runner {i}: {name}")
    
    return runner_names

def show_current_display_settings():
    """Show current display configuration"""
    
    try:
        gui_config = load_json_with_comments("config.Gui.json")
        demo_config = load_json_with_comments("config.Demo.json")
        debug_config = load_json_with_comments("config.Debug.json")
        
        print("\nCURRENT DISPLAY SETTINGS:")
        print("=" * 50)
        
        print("GUI SETTINGS:")
        print(f"  Runner Name Length: {gui_config.get('TruncateRunnerNameLength', 'N/A')}")
        print(f"  Results Type: {gui_config.get('ResultsShowBetsType', 'N/A')}")
        print(f"  Next Event Info: {gui_config.get('ResultsScreenShowNextEventInformation', 'N/A')}")
        
        print("\nDEMO SETTINGS:")
        print(f"  Game Number: {demo_config.get('DemoGameNumber', 'N/A')}")
        print(f"  Game Type: {demo_config.get('DemoGameType', 'N/A')}")
        print(f"  Runners: {demo_config.get('DemoNumberOfRunners', 'N/A')}")
        print(f"  Distance: {demo_config.get('DemoRaceDistance', 'N/A')}m")
        print(f"  Track: {demo_config.get('DemoTrack', 'N/A')}")
        print(f"  Message: {demo_config.get('DemoMessageText', 'N/A')[:50]}...")
        
        print("\nDEBUG SETTINGS:")
        print(f"  Debug UI: {debug_config.get('ShowDebugUI', 'N/A')}")
        print(f"  Show FPS: {debug_config.get('ShowFPS', 'N/A')}")
        print(f"  Show Cameras: {debug_config.get('ShowCameras', 'N/A')}")
        
    except Exception as e:
        print(f"ERROR reading display settings: {e}")

def create_enhanced_display_combo(winner_number):
    """Create enhanced display + winner combination"""
    
    print(f"\nCREATING ENHANCED DISPLAY + WINNER #{winner_number} COMBO")
    print("=" * 60)
    
    # Enable enhanced display
    if not enable_enhanced_gui_display():
        return False
    
    if not enable_enhanced_demo_display():
        return False
    
    if not enable_debug_with_stats():
        return False
    
    # Configure winner
    try:
        backup_config("config.BernieSimulator.DD.json")
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Winner configurations with display-friendly settings
        winner_configs = {
            1: {"fast": 0.98, "slow": 0.30, "swop": 0.001, "game": 1001, "style": "Dominant Leader"},
            2: {"fast": 0.92, "slow": 0.38, "swop": 2.0, "game": 2002, "style": "Comeback Hero"},
            3: {"fast": 0.90, "slow": 0.42, "swop": 4.0, "game": 3003, "style": "Late Surge"}
        }
        
        if winner_number not in winner_configs:
            print(f"ERROR: Winner must be 1-3, got {winner_number}")
            return False
        
        winner_config = winner_configs[winner_number]
        
        # Apply settings
        for distance in ["800", "1000"]:
            if distance in config:
                config[distance]["FinishSpeedFastFinisher"] = winner_config["fast"]
                config[distance]["FinishSpeedSlowFinisher"] = winner_config["slow"]
                config[distance]["SwopThreshold"] = winner_config["swop"]
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        
        # Update demo with winner info
        demo_config = load_json_with_comments("config.Demo.json")
        demo_config["DemoGameNumber"] = winner_config["game"]
        demo_config["DemoMessageText"] = f"GAME #{winner_config['game']} - WINNER: RUNNER #{winner_number} ({winner_config['style']}) - 8 RUNNERS - 1000M - TRACK: PalmRidge_TB"
        save_json_with_formatting("config.Demo.json", demo_config)
        
        print(f"* Winner #{winner_number} configured with enhanced display")
        print(f"* Style: {winner_config['style']}")
        print(f"* Game Number: {winner_config['game']}")
        
        return True
        
    except Exception as e:
        print(f"ERROR configuring winner: {e}")
        return False

def main():
    print("VSEKiron Enhanced Display Controller")
    print("=" * 60)
    print("Enable game numbers, player names, stats, and detailed information")
    print()
    
    while True:
        print("DISPLAY ENHANCEMENT OPTIONS:")
        print("1. Enable enhanced GUI display")
        print("2. Enable enhanced demo display")
        print("3. Enable debug mode with stats")
        print("4. Show current display settings")
        print("5. Enhanced Display + Winner #1")
        print("6. Enhanced Display + Winner #2") 
        print("7. Enhanced Display + Winner #3")
        print("8. Create custom runner names")
        print("9. Exit")
        
        choice = input("\nEnter your choice (1-9): ").strip()
        
        if choice == "1":
            if enable_enhanced_gui_display():
                print("\nSUCCESS! Enhanced GUI display enabled")
                print("* Full runner names will be shown")
                print("* All result types displayed")
                print("* Next event information enabled")
            else:
                print("\nFailed to enable enhanced GUI display")
        
        elif choice == "2":
            if enable_enhanced_demo_display():
                print("\nSUCCESS! Enhanced demo display enabled")
                print("* Game information in demo message")
                print("* Extended message display time")
                print("* All runners shown in parade")
            else:
                print("\nFailed to enable enhanced demo display")
        
        elif choice == "3":
            if enable_debug_with_stats():
                print("\nSUCCESS! Debug mode with stats enabled")
                print("* Debug UI with comprehensive information")
                print("* FPS counter enabled")
                print("* Camera controls available")
            else:
                print("\nFailed to enable debug mode")
        
        elif choice == "4":
            show_current_display_settings()
        
        elif choice in ["5", "6", "7"]:
            winner = int(choice) - 4
            if create_enhanced_display_combo(winner):
                print(f"\nSUCCESS! Enhanced Display + Winner #{winner} configured")
                print("* All display enhancements enabled")
                print("* Game numbers and stats visible")
                print("* Runner names and information displayed")
                print(f"* Winner #{winner} set with detailed information")
                print("\nStart VSEKiron.exe to see enhanced display!")
            else:
                print(f"\nFailed to configure enhanced display + winner #{winner}")
        
        elif choice == "8":
            create_custom_runner_names()
        
        elif choice == "9":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-9")
        
        print()

if __name__ == "__main__":
    main()
