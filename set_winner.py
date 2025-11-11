#!/usr/bin/env python3
"""
VSEKiron Winner Control Script
Sets specific runners (1, 2, or 3) to win in demo mode
"""

import json
import os
import shutil
from datetime import datetime

def backup_config(config_file):
    """Backup a configuration file"""
    if os.path.exists(config_file):
        backup_name = f"{config_file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        shutil.copy2(config_file, backup_name)
        print(f"✅ Backed up: {config_file} -> {backup_name}")

def set_winner(winner_number, game_type="DD", distance=1000):
    """
    Set a specific runner to win
    winner_number: 1, 2, or 3
    game_type: DD (Thoroughbreds), GH (Greyhounds), HR (Harness), PH (Platinum Hounds)
    distance: race distance
    """
    
    config_file = f"config.BernieSimulator.{game_type}.json"
    
    if not os.path.exists(config_file):
        print(f"❌ Config file not found: {config_file}")
        return False
    
    # Backup original
    backup_config(config_file)
    
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        distance_key = str(distance)
        if distance_key not in config:
            print(f"❌ Distance {distance}m not found in {config_file}")
            print(f"Available distances: {list(config.keys())}")
            return False
        
        print(f"🎯 Setting Runner #{winner_number} to win in {distance}m races")
        
        # Configure settings based on winner position
        if winner_number == 1:
            # Runner 1 wins - early leader dominates
            config[distance_key]["FinishSpeedFastFinisher"] = 0.95
            config[distance_key]["FinishSpeedSlowFinisher"] = 0.35
            config[distance_key]["SwopThreshold"] = 0.01  # No position changes
            config[distance_key]["StartSpread"] = 0.05    # Very tight start
            # Racing line: Runner 1 takes early lead and maintains it
            config[distance_key]["RacingLine"] = [1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 2:
            # Runner 2 wins - comes from behind
            config[distance_key]["FinishSpeedFastFinisher"] = 0.90
            config[distance_key]["FinishSpeedSlowFinisher"] = 0.40
            config[distance_key]["SwopThreshold"] = 2.0    # Some position changes
            config[distance_key]["StartSpread"] = 0.3      # Moderate spread
            # Racing line: Runner 2 starts slow, accelerates to win
            config[distance_key]["RacingLine"] = [0.1, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
            
        elif winner_number == 3:
            # Runner 3 wins - late surge
            config[distance_key]["FinishSpeedFastFinisher"] = 0.88
            config[distance_key]["FinishSpeedSlowFinisher"] = 0.42
            config[distance_key]["SwopThreshold"] = 3.0    # More position changes
            config[distance_key]["StartSpread"] = 0.4      # Wider spread
            # Racing line: Runner 3 makes late charge
            config[distance_key]["RacingLine"] = [0.1, 0.1, 0.1, 0.1, 0.2, 0.2, 0.3, 0.4, 0.6, 0.8, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
        
        # Additional settings to ensure consistency
        config[distance_key]["MaximumSwopDuration"] = 50
        config[distance_key]["MinimumSwopDuration"] = 20
        config[distance_key]["MinimumSwopDistance"] = 0.8
        config[distance_key]["GeneralCurveSize"] = 15.0
        config[distance_key]["MaxDepthChange"] = 0.001
        
        # Save the modified configuration
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"✅ Runner #{winner_number} is now set to win {distance}m races!")
        return True
        
    except Exception as e:
        print(f"❌ Error modifying {config_file}: {e}")
        return False

def set_demo_game_number(game_number):
    """Set a specific game number for demo mode"""
    config_file = "config.Demo.json"
    
    if not os.path.exists(config_file):
        print(f"❌ Demo config file not found: {config_file}")
        return False
    
    backup_config(config_file)
    
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        config["DemoRandomGameNumber"] = False
        config["DemoGameNumber"] = game_number
        
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"✅ Demo game number set to: {game_number}")
        return True
        
    except Exception as e:
        print(f"❌ Error modifying demo config: {e}")
        return False

def main():
    print("🏁 VSEKiron Winner Control")
    print("=" * 40)
    print("This script sets specific runners to win in demo mode")
    print()
    
    # Get winner choice
    while True:
        try:
            winner = int(input("Which runner should win? (1, 2, or 3): ").strip())
            if winner in [1, 2, 3]:
                break
            else:
                print("❌ Please enter 1, 2, or 3")
        except ValueError:
            print("❌ Please enter a valid number")
    
    # Get game type
    print("\nGame Types:")
    print("1. Thoroughbreds (Horse Racing)")
    print("2. Greyhounds (Dog Racing)")
    print("3. Harness Racing")
    print("4. Platinum Hounds (3D Dogs)")
    
    game_types = {"1": "DD", "2": "GH", "3": "HR", "4": "PH"}
    
    while True:
        game_choice = input("Select game type (1-4): ").strip()
        if game_choice in game_types:
            game_type = game_types[game_choice]
            break
        else:
            print("❌ Please enter 1, 2, 3, or 4")
    
    # Get distance
    distances = {
        "DD": [800, 1000, 1400, 1600, 2000],
        "GH": [375, 520, 720],
        "HR": [610, 700, 800],
        "PH": [375, 520, 720]
    }
    
    print(f"\nAvailable distances for this game type: {distances[game_type]}")
    
    while True:
        try:
            distance = int(input("Enter race distance: ").strip())
            if distance in distances[game_type]:
                break
            else:
                print(f"❌ Please enter one of: {distances[game_type]}")
        except ValueError:
            print("❌ Please enter a valid number")
    
    # Get game number
    while True:
        try:
            game_number = int(input("Enter game number (e.g., 1001): ").strip() or "1001")
            break
        except ValueError:
            print("❌ Please enter a valid number")
    
    print(f"\n🔧 Configuring:")
    print(f"   Winner: Runner #{winner}")
    print(f"   Game Type: {['', 'Thoroughbreds', 'Greyhounds', 'Harness', 'Platinum Hounds'][int(game_choice)]}")
    print(f"   Distance: {distance}m")
    print(f"   Game Number: {game_number}")
    
    confirm = input("\nProceed? (y/n): ").strip().lower()
    if confirm != 'y':
        print("❌ Cancelled")
        return
    
    # Apply configurations
    success1 = set_winner(winner, game_type, distance)
    success2 = set_demo_game_number(game_number)
    
    if success1 and success2:
        print("\n🎉 Configuration Complete!")
        print(f"✅ Runner #{winner} will now win in demo mode")
        print("✅ Start VSEKiron.exe to see the results")
        print("\n📝 Note: Original configs have been backed up")
    else:
        print("\n❌ Configuration failed. Check error messages above.")

if __name__ == "__main__":
    main()
