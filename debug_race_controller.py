#!/usr/bin/env python3
"""
Debug Mode Race Controller
Complete control over race names, outcomes, results, and next games
"""

import utils.clients
import utils.http_session
import utils.session
import json
import os
import shutil
import re
import time
from datetime import datetime

import utils.transport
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

def setup_custom_race(race_name, game_number, winner, track_name="Custom_Track"):
    """Setup a completely custom race with specific parameters"""
    
    print(f"SETTING UP CUSTOM RACE: {race_name}")
    print("=" * 60)
    
    try:
        # Configure demo settings
        demo_config = load_json_with_comments("config.Demo.json")
        
        demo_config["DemoGameNumber"] = game_number
        demo_config["DemoTrack"] = track_name
        demo_config["DemoMessageText"] = f"{race_name} - GAME #{game_number} - WINNER: RUNNER #{winner}"
        demo_config["DemoMessageCycles"] = 15  # Show message longer
        demo_config["DemoMessageYPosition"] = 30  # Position on screen
        
        save_json_with_formatting("config.Demo.json", demo_config)
        
        # Configure winner
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Extreme settings to guarantee winner
        winner_settings = {
            "FinishSpeedFastFinisher": 0.95,
            "FinishSpeedSlowFinisher": 0.25,
            "SwopThreshold": 0.1,
            "StartSpread": 0.05,
            "RacingLine": [0.1] * 8 + [1.0] * 8 if winner <= 4 else [0.05] * 12 + [1.0] * 4
        }
        
        for distance in ["800", "1000"]:
            if distance in config:
                for key, value in winner_settings.items():
                    config[distance][key] = value
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        
        print(f"* Race Name: {race_name}")
        print(f"* Game Number: {game_number}")
        print(f"* Winner: Runner #{winner}")
        print(f"* Track: {track_name}")
        
        return True
        
    except Exception as e:
        print(f"ERROR setting up custom race: {e}")
        return False

def create_race_sequence(start_game_number, num_races, winners_list):
    """Create a sequence of races with predetermined winners"""
    
    print(f"CREATING RACE SEQUENCE: {num_races} races starting from game #{start_game_number}")
    print("=" * 70)
    
    race_names = [
        "The Championship Stakes",
        "Golden Cup Classic", 
        "Thunder Valley Derby",
        "Lightning Speed Stakes",
        "Storm Chaser Handicap",
        "Fire Mountain Cup",
        "Ice Breaker Stakes",
        "Star Gazer Classic"
    ]
    
    tracks = [
        "PalmRidge_TB",
        "Bakersfield_TB", 
        "Milnerton_TB",
        "Championship_Track",
        "Thunder_Valley",
        "Lightning_Downs"
    ]
    
    sequence = []
    
    for i in range(num_races):
        race_info = {
            "game_number": start_game_number + i,
            "race_name": race_names[i % len(race_names)],
            "track": tracks[i % len(tracks)],
            "winner": winners_list[i % len(winners_list)],
            "distance": 1000 if i % 2 == 0 else 800
        }
        sequence.append(race_info)
        print(f"Race {i+1}: {race_info['race_name']} - Game #{race_info['game_number']} - Winner: Runner #{race_info['winner']}")
    
    # Save sequence to file for reference
    with open("race_sequence.json", "w") as f:
        json.dump(sequence, f, indent=2)
    
    print(f"\n* Race sequence saved to race_sequence.json")
    print(f"* Use 'Load Next Race' to cycle through sequence")
    
    return sequence

def setup_next_race_from_sequence():
    """Load the next race from the sequence"""
    
    try:
        if not os.path.exists("race_sequence.json"):
            print("No race sequence found. Create one first.")
            return False
        
        with open("race_sequence.json", "r") as f:
            sequence = json.load(f)
        
        if not sequence:
            print("Race sequence is empty.")
            return False
        
        # Get current game number
        demo_config = load_json_with_comments("config.Demo.json")
        current_game = demo_config.get("DemoGameNumber", 0)
        
        # Find next race in sequence
        next_race = None
        for race in sequence:
            if race["game_number"] > current_game:
                next_race = race
                break
        
        if not next_race:
            # Loop back to first race
            next_race = sequence[0]
            print("Looping back to first race in sequence")
        
        # Setup the next race
        success = setup_custom_race(
            next_race["race_name"],
            next_race["game_number"], 
            next_race["winner"],
            next_race["track"]
        )
        
        if success:
            print(f"\nNext race loaded: {next_race['race_name']}")
            print(f"Game #{next_race['game_number']} - Winner: Runner #{next_race['winner']}")
        
        return success
        
    except Exception as e:
        print(f"ERROR loading next race: {e}")
        return False

def create_photo_finish_race(game_number):
    """Create an exciting photo finish race"""
    
    print("CREATING PHOTO FINISH RACE")
    print("=" * 40)
    
    try:
        config = load_json_with_comments("config.BernieSimulator.DD.json")
        
        # Settings for extremely close finish
        photo_settings = {
            "FinishSpeedFastFinisher": 0.76,
            "FinishSpeedSlowFinisher": 0.74,  # Very close speeds
            "SwopThreshold": 10.0,            # Lots of position changes
            "StartSpread": 0.4,               # Wide spread start
            "MaximumSwopDuration": 150,       # Long battles
            "MinimumSwopDuration": 80,        # Sustained competition
            "RacingLine": [0.4] * 16          # Everyone competitive throughout
        }
        
        for distance in ["800", "1000"]:
            if distance in config:
                for key, value in photo_settings.items():
                    config[distance][key] = value
        
        save_json_with_formatting("config.BernieSimulator.DD.json", config)
        
        # Update demo message
        demo_config = load_json_with_comments("config.Demo.json")
        demo_config["DemoGameNumber"] = game_number
        demo_config["DemoMessageText"] = f"PHOTO FINISH SPECIAL - GAME #{game_number} - ANYONE CAN WIN!"
        save_json_with_formatting("config.Demo.json", demo_config)
        
        print(f"* Photo finish race configured for Game #{game_number}")
        print("* All runners will be extremely competitive")
        print("* Winner will be decided by photo finish")
        
        return True
        
    except Exception as e:
        print(f"ERROR creating photo finish race: {e}")
        return False

def show_debug_hotkeys():
    """Display all debug mode hotkeys"""
    
    print("\nDEBUG MODE HOTKEYS REFERENCE")
    print("=" * 50)
    print("WINNER CONTROL:")
    print("  F1-F8        - Force Runner 1-8 to win current race")
    print("  Ctrl+1-8     - Set Runner 1-8 as permanent winner")
    print("  Shift+1-8    - Make runner surge ahead")
    print("  Alt+1-8      - Make runner fall back")
    print()
    print("POSITION CONTROL:")
    print("  P+1-8        - Move runner to 1st position")
    print("  L+1-8        - Move runner to last position")
    print("  M+1-8        - Move runner to middle pack")
    print()
    print("SPEED CONTROL:")
    print("  +/- + 1-8    - Increase/decrease runner speed")
    print("  Ctrl+Max+1-8 - Set maximum speed")
    print("  Ctrl+Min+1-8 - Set minimum speed")
    print()
    print("RACE CONTROL:")
    print("  Space        - Pause/Resume race")
    print("  R            - Restart current race")
    print("  N            - Skip to next race")
    print("  Ctrl+N       - Configure next race")
    print()
    print("DISPLAY CONTROL:")
    print("  Tab          - Toggle debug panel")
    print("  F9           - Toggle FPS counter")
    print("  F11          - Toggle runner info")
    print("  C            - Cycle camera modes")
    print()
    print("RESULTS CONTROL:")
    print("  Ctrl+R+1-8   - Set finish order")
    print("  Alt+R        - Randomize positions")
    print("  Ctrl+T       - Edit finish times")

def main():
    print("Debug Mode Race Controller")
    print("=" * 50)
    print("Complete control over races, names, outcomes, and results")
    print()
    
    while True:
        print("DEBUG RACE CONTROL OPTIONS:")
        print("1. Setup custom race (name, winner, track)")
        print("2. Create race sequence (multiple races)")
        print("3. Load next race from sequence")
        print("4. Create photo finish race")
        print("5. Show debug hotkeys reference")
        print("6. Quick winner setup (Runner 1-8)")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            race_name = input("Enter race name: ").strip() or "Custom Championship"
            game_number = int(input("Enter game number: ").strip() or "9999")
            winner = int(input("Enter winner (1-8): ").strip() or "1")
            track = input("Enter track name: ").strip() or "Custom_Track"
            
            if setup_custom_race(race_name, game_number, winner, track):
                print(f"\nCustom race '{race_name}' configured!")
                print("Start the game to see your custom race")
            else:
                print("\nFailed to setup custom race")
        
        elif choice == "2":
            start_num = int(input("Starting game number: ").strip() or "10000")
            num_races = int(input("Number of races: ").strip() or "5")
            
            print("Enter winners for each race (e.g., 1,2,3,1,2):")
            winners_input = input("Winners: ").strip() or "1,2,3,1,2"
            winners = [int(x.strip()) for x in winners_input.split(",")]
            
            sequence = create_race_sequence(start_num, num_races, winners)
            if sequence:
                print(f"\nRace sequence created with {len(sequence)} races!")
            else:
                print("\nFailed to create race sequence")
        
        elif choice == "3":
            if setup_next_race_from_sequence():
                print("\nNext race loaded from sequence!")
                print("Restart the game to see the new race")
            else:
                print("\nFailed to load next race")
        
        elif choice == "4":
            game_number = int(input("Enter game number for photo finish: ").strip() or "8888")
            if create_photo_finish_race(game_number):
                print(f"\nPhoto finish race configured for Game #{game_number}!")
                print("This will be an extremely close race")
            else:
                print("\nFailed to create photo finish race")
        
        elif choice == "5":
            show_debug_hotkeys()
        
        elif choice == "6":
            winner = int(input("Enter winner (1-8): ").strip() or "1")
            game_number = int(input("Enter game number: ").strip() or str(1000 + winner * 1000))
            
            if setup_custom_race(f"Quick Setup Race", game_number, winner):
                print(f"\nRunner #{winner} configured to win Game #{game_number}!")
            else:
                print("\nFailed to setup quick winner")
        
        elif choice == "7":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-7")
        
        print()

if __name__ == "__main__":
    main()
