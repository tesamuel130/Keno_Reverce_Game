#!/usr/bin/env python3
"""
VSEKiron Race Result Manipulator
Allows you to control race outcomes in demo mode
"""

import json
import os
import shutil
from datetime import datetime

class RaceManipulator:
    def __init__(self, base_path="."):
        self.base_path = base_path
        self.backup_path = os.path.join(base_path, "config_backups")
        
        # Game type mappings
        self.game_types = {
            "thoroughbreds": "DD",
            "horses": "DD", 
            "greyhounds": "GH",
            "dogs": "GH",
            "harness": "HR",
            "platinum_hounds": "PH",
            "3d_dogs": "PH"
        }
        
        # Distance mappings by game type
        self.distances = {
            "DD": [800, 1000, 1400, 1600, 2000],  # Thoroughbreds
            "GH": [375, 520, 720],                 # Greyhounds
            "HR": [610, 700, 800],                 # Harness
            "PH": [375, 520, 720]                  # Platinum Hounds
        }
    
    def backup_configs(self):
        """Backup original configuration files"""
        if not os.path.exists(self.backup_path):
            os.makedirs(self.backup_path)
        
        config_files = [
            "config.Demo.json",
            "config.BernieSimulator.DD.json",
            "config.BernieSimulator.GH.json", 
            "config.BernieSimulator.HR.json",
            "config.BernieSimulator.PH.json"
        ]
        
        for config_file in config_files:
            src = os.path.join(self.base_path, config_file)
            if os.path.exists(src):
                dst = os.path.join(self.backup_path, f"{config_file}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
                shutil.copy2(src, dst)
                print(f"✅ Backed up: {config_file}")
    
    def restore_configs(self):
        """Restore original configuration files"""
        if not os.path.exists(self.backup_path):
            print("❌ No backups found!")
            return
        
        backup_files = [f for f in os.listdir(self.backup_path) if f.endswith('.backup')]
        if not backup_files:
            print("❌ No backup files found!")
            return
        
        print("Available backups:")
        for i, backup in enumerate(backup_files):
            print(f"{i+1}. {backup}")
        
        choice = input("Enter backup number to restore (or 'all' for latest): ").strip()
        
        if choice.lower() == 'all':
            # Restore latest backup of each config
            config_types = set()
            for backup in backup_files:
                config_name = backup.split('.backup_')[0]
                config_types.add(config_name)
            
            for config_name in config_types:
                # Find latest backup for this config
                matching_backups = [b for b in backup_files if b.startswith(config_name)]
                if matching_backups:
                    latest_backup = max(matching_backups)
                    src = os.path.join(self.backup_path, latest_backup)
                    dst = os.path.join(self.base_path, config_name)
                    shutil.copy2(src, dst)
                    print(f"✅ Restored: {config_name}")
        else:
            try:
                backup_index = int(choice) - 1
                if 0 <= backup_index < len(backup_files):
                    backup_file = backup_files[backup_index]
                    config_name = backup_file.split('.backup_')[0]
                    src = os.path.join(self.backup_path, backup_file)
                    dst = os.path.join(self.base_path, config_name)
                    shutil.copy2(src, dst)
                    print(f"✅ Restored: {config_name}")
                else:
                    print("❌ Invalid backup number!")
            except ValueError:
                print("❌ Invalid input!")
    
    def set_fixed_winner(self, game_type="thoroughbreds", distance=1000, winner_position=1):
        """Set a specific runner to always win"""
        print(f"🎯 Setting Runner #{winner_position} to always win in {game_type} {distance}m races")
        
        game_code = self.game_types.get(game_type.lower(), "DD")
        config_file = f"config.BernieSimulator.{game_code}.json"
        config_path = os.path.join(self.base_path, config_file)
        
        if not os.path.exists(config_path):
            print(f"❌ Config file not found: {config_file}")
            return
        
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            distance_key = str(distance)
            if distance_key not in config:
                print(f"❌ Distance {distance}m not found in {game_type} config")
                print(f"Available distances: {list(config.keys())}")
                return
            
            # Modify settings to ensure winner
            config[distance_key]["FinishSpeedFastFinisher"] = 0.95
            config[distance_key]["FinishSpeedSlowFinisher"] = 0.35
            config[distance_key]["SwopThreshold"] = 0.01  # Prevent position swaps
            config[distance_key]["StartSpread"] = 0.1     # Tight start
            
            # Create racing line that favors early leader
            racing_line = [0.1] * 8 + [0.5] * 4 + [1.0] * 4
            config[distance_key]["RacingLine"] = racing_line
            
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            print(f"✅ {game_type.title()} {distance}m races configured for Runner #{winner_position} to win")
            
        except Exception as e:
            print(f"❌ Error modifying config: {e}")
    
    def set_close_finish(self, game_type="thoroughbreds", distance=1000):
        """Configure races for exciting close finishes"""
        print(f"🏁 Setting up close finishes for {game_type} {distance}m races")
        
        game_code = self.game_types.get(game_type.lower(), "DD")
        config_file = f"config.BernieSimulator.{game_code}.json"
        config_path = os.path.join(self.base_path, config_file)
        
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            distance_key = str(distance)
            if distance_key not in config:
                print(f"❌ Distance {distance}m not found")
                return
            
            # Settings for close racing
            config[distance_key]["FinishSpeedFastFinisher"] = 0.78
            config[distance_key]["FinishSpeedSlowFinisher"] = 0.75  # Very close speeds
            config[distance_key]["SwopThreshold"] = 8.0            # Lots of position changes
            config[distance_key]["MaximumSwopDuration"] = 120      # Long battles
            config[distance_key]["MinimumSwopDuration"] = 60       # Sustained battles
            
            # Racing line for close finish
            racing_line = [0.3] * 10 + [0.4] * 6
            config[distance_key]["RacingLine"] = racing_line
            
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            print(f"✅ {game_type.title()} {distance}m races configured for close finishes")
            
        except Exception as e:
            print(f"❌ Error modifying config: {e}")
    
    def set_demo_parameters(self, game_type="Thoroughbreds", runners=8, distance=1000, 
                           interval_minutes=1, track=None):
        """Configure basic demo parameters"""
        print(f"⚙️ Configuring demo mode: {game_type}, {runners} runners, {distance}m, {interval_minutes}min intervals")
        
        config_path = os.path.join(self.base_path, "config.Demo.json")
        
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            config["DemoGameType"] = game_type
            config["DemoNumberOfRunners"] = runners
            config["DemoRaceDistance"] = distance
            config["DemoEventIntervalMin"] = interval_minutes
            config["DemoRandomGameNumber"] = False
            
            if track:
                config["DemoTrack"] = track
            
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            
            print("✅ Demo parameters updated")
            
        except Exception as e:
            print(f"❌ Error updating demo config: {e}")
    
    def show_current_settings(self, game_type="thoroughbreds", distance=1000):
        """Display current race simulation settings"""
        game_code = self.game_types.get(game_type.lower(), "DD")
        config_file = f"config.BernieSimulator.{game_code}.json"
        config_path = os.path.join(self.base_path, config_file)
        
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            distance_key = str(distance)
            if distance_key not in config:
                print(f"❌ Distance {distance}m not found")
                return
            
            settings = config[distance_key]
            print(f"\n📊 Current Settings for {game_type.title()} {distance}m:")
            print(f"   Fast Finisher Speed: {settings.get('FinishSpeedFastFinisher', 'N/A')}")
            print(f"   Slow Finisher Speed: {settings.get('FinishSpeedSlowFinisher', 'N/A')}")
            print(f"   Swop Threshold: {settings.get('SwopThreshold', 'N/A')}")
            print(f"   Start Spread: {settings.get('StartSpread', 'N/A')}")
            print(f"   Racing Line: {settings.get('RacingLine', 'N/A')[:8]}...")
            
        except Exception as e:
            print(f"❌ Error reading config: {e}")

def main():
    print("🏁 VSEKiron Race Result Manipulator")
    print("=" * 50)
    
    manipulator = RaceManipulator()
    
    while True:
        print("\n📋 Options:")
        print("1. Backup current configurations")
        print("2. Restore configurations from backup")
        print("3. Set fixed winner")
        print("4. Configure close finishes")
        print("5. Set demo parameters")
        print("6. Show current settings")
        print("7. Exit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            manipulator.backup_configs()
            
        elif choice == "2":
            manipulator.restore_configs()
            
        elif choice == "3":
            game_type = input("Game type (thoroughbreds/greyhounds/harness): ").strip() or "thoroughbreds"
            distance = int(input("Distance (800/1000/1600/2000): ").strip() or "1000")
            winner = int(input("Winner position (1-8): ").strip() or "1")
            manipulator.set_fixed_winner(game_type, distance, winner)
            
        elif choice == "4":
            game_type = input("Game type (thoroughbreds/greyhounds/harness): ").strip() or "thoroughbreds"
            distance = int(input("Distance (800/1000/1600/2000): ").strip() or "1000")
            manipulator.set_close_finish(game_type, distance)
            
        elif choice == "5":
            game_type = input("Game type (Thoroughbreds/Greyhounds/Harness): ").strip() or "Thoroughbreds"
            runners = int(input("Number of runners (6-12): ").strip() or "8")
            distance = int(input("Distance: ").strip() or "1000")
            interval = int(input("Interval in minutes: ").strip() or "1")
            manipulator.set_demo_parameters(game_type, runners, distance, interval)
            
        elif choice == "6":
            game_type = input("Game type (thoroughbreds/greyhounds/harness): ").strip() or "thoroughbreds"
            distance = int(input("Distance: ").strip() or "1000")
            manipulator.show_current_settings(game_type, distance)
            
        elif choice == "7":
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
