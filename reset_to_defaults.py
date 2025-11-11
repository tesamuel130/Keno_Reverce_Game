#!/usr/bin/env python3
"""
Reset VSEKiron Configuration to Defaults
Disables demo mode and resets all configurations to default values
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
        print(f"* Backed up: {config_file}")
        return True
    return False

def reset_demo_config():
    """Reset demo configuration to disable demo mode"""
    
    print("RESETTING DEMO CONFIGURATION")
    print("=" * 40)
    
    if not backup_config("config.Demo.json"):
        print("config.Demo.json not found, creating default...")
    
    # Default demo configuration with demo mode DISABLED
    default_demo_config = {
        "__type": "Luma.VSE.VSEDemoSettings, Assembly-CSharp",
        "DemoMode": False,  # DISABLED
        "DemoGameType": "Thoroughbreds",
        "DemoNumberOfRunners": 8,
        "DemoSilkSet": 0,
        "DemoRaceDistance": 1000,
        "DemoTrack": "PalmRidge_TB",
        "DemoModifierTag": "",
        "DemoCycleTracks": False,
        "DemoTimeOfDay": "Day",
        "DemoFlipTrack": False,
        "DemoScenarioID": 0,
        "DemoCycleScenarios": False,
        "DemoRandomGameNumber": False,
        "DemoGameNumber": 1000,
        "DemoMessageText": "",
        "DemoMessageYPosition": 100,
        "DemoMessageCycles": 4,
        "DemoTestRestart": False,
        "DemoTestErrorScreen": False,
        "DemoTestJackpots": False,
        "DemoTestResultsNextGame": False,
        "DemoEventIntervalMin": 180,  # Default 3 minutes
        "DemoUseFixedPreskinnedRunnerSkin": False,
        "DemoFixedPreskinnedRunnerSkin": 0,
        "DemoParadeRunnerWindowPos": {
            "__type": "UnityEngine.Vector2, UnityEngine",
            "x": 0,
            "y": 0
        },
        "DemoParadeRunnerWindowSize": {
            "__type": "UnityEngine.Vector2, UnityEngine",
            "x": 1280,
            "y": 720
        },
        "DemoUseSingleParadeRunner": False,
        "DemoSingleParadeRunner": 0
    }
    
    with open("config.Demo.json", "w") as f:
        json.dump(default_demo_config, f, indent=2)
    
    print("* Demo mode DISABLED")
    print("* Demo configuration reset to defaults")
    return True

def reset_debug_config():
    """Reset debug configuration to defaults"""
    
    print("\nRESETTING DEBUG CONFIGURATION")
    print("=" * 40)
    
    backup_config("config.Debug.json")
    
    # Default debug configuration
    default_debug_config = {
        "__type": "Luma.VSE.VSEDebugSettings, Assembly-CSharp",
        "ShowDebugUI": False,  # Disabled by default
        "ShowCameras": False,
        "ShowFPS": False,
        "FastRaces": False,
        "RecordScreen": False,
        "UIScreenPosition": {
            "__type": "UnityEngine.Vector2, UnityEngine",
            "x": 30,
            "y": 30
        }
    }
    
    with open("config.Debug.json", "w") as f:
        json.dump(default_debug_config, f, indent=2)
    
    print("* Debug UI disabled")
    print("* Debug configuration reset to defaults")
    return True

def reset_bernie_simulator_configs():
    """Reset Bernie Simulator configurations to defaults"""
    
    print("\nRESETTING BERNIE SIMULATOR CONFIGURATIONS")
    print("=" * 50)
    
    # Default Bernie Simulator settings for different race types
    configs = {
        "config.BernieSimulator.DD.json": {  # Thoroughbreds
            "800": {
                "FinishSpeedFastFinisher": 0.8,
                "FinishSpeedSlowFinisher": 0.6,
                "SwopThreshold": 8.0,
                "StartSpread": 0.3,
                "MaximumSwopDuration": 40,
                "MinimumSwopDuration": 15,
                "MinimumSwopDistance": 0.7,
                "GeneralCurveSize": 5.0,
                "MaxDepthChange": 0.001,
                "RacingLine": [0.3, 0.3, 0.4, 0.4, 0.5, 0.5, 0.6, 0.6, 0.7, 0.7, 0.8, 0.8, 0.9, 0.9, 1.0, 1.0]
            },
            "1000": {
                "FinishSpeedFastFinisher": 0.8,
                "FinishSpeedSlowFinisher": 0.6,
                "SwopThreshold": 8.0,
                "StartSpread": 0.3,
                "MaximumSwopDuration": 40,
                "MinimumSwopDuration": 15,
                "MinimumSwopDistance": 0.7,
                "GeneralCurveSize": 5.0,
                "MaxDepthChange": 0.001,
                "RacingLine": [0.3, 0.3, 0.4, 0.4, 0.5, 0.5, 0.6, 0.6, 0.7, 0.7, 0.8, 0.8, 0.9, 0.9, 1.0, 1.0]
            }
        },
        "config.BernieSimulator.HR.json": {  # Harness Racing
            "610": {
                "FinishSpeedFastFinisher": 0.75,
                "FinishSpeedSlowFinisher": 0.55,
                "SwopThreshold": 6.0,
                "StartSpread": 0.25,
                "MaximumSwopDuration": 35,
                "MinimumSwopDuration": 12,
                "MinimumSwopDistance": 0.65,
                "GeneralCurveSize": 4.5,
                "MaxDepthChange": 0.001,
                "RacingLine": [0.35, 0.35, 0.45, 0.45, 0.55, 0.55, 0.65, 0.65, 0.75, 0.75, 0.85, 0.85, 0.95, 0.95, 1.0, 1.0]
            },
            "700": {
                "FinishSpeedFastFinisher": 0.75,
                "FinishSpeedSlowFinisher": 0.55,
                "SwopThreshold": 6.0,
                "StartSpread": 0.25,
                "MaximumSwopDuration": 35,
                "MinimumSwopDuration": 12,
                "MinimumSwopDistance": 0.65,
                "GeneralCurveSize": 4.5,
                "MaxDepthChange": 0.001,
                "RacingLine": [0.35, 0.35, 0.45, 0.45, 0.55, 0.55, 0.65, 0.65, 0.75, 0.75, 0.85, 0.85, 0.95, 0.95, 1.0, 1.0]
            }
        }
    }
    
    for config_file, config_data in configs.items():
        if os.path.exists(config_file):
            backup_config(config_file)
            
            with open(config_file, "w") as f:
                json.dump(config_data, f, indent=2)
            
            print(f"* Reset {config_file} to defaults")
        else:
            print(f"* {config_file} not found, skipping")
    
    return True

def reset_gui_config():
    """Reset GUI configuration to defaults"""
    
    print("\nRESETTING GUI CONFIGURATION")
    print("=" * 35)
    
    backup_config("config.Gui.json")
    
    # Default GUI settings
    default_gui_config = {
        "__type": "Luma.VSE.VSEGuiSettings, Assembly-CSharp",
        "TruncateRunnerNameLength": 12,  # Default truncation
        "ResultsShowBetsType": "Win",    # Default to Win only
        "ResultsScreenShowNextEventInformation": False,
        "GuiFadeInTime": 1.0,
        "UseDynamicLoadingScreens": False
    }
    
    with open("config.Gui.json", "w") as f:
        json.dump(default_gui_config, f, indent=2)
    
    print("* GUI settings reset to defaults")
    return True

def create_default_visionviewer_command():
    """Create a default VisionViewer command without demo mode"""
    
    command = '''start VisionViewer.exe Server="127.0.0.1" Racing "Enable_DashingDerby=true" "Enable_PlatinumHounds=false" "Enable_MotorRacing=false" "Enable_HorsesEqual=false" "Enable_HarnessRacing=false" "Enable_CycleRacing=false" "Enable_SpeedSkating=false" "Enable_SteepleChase=false" "Enable_SingleSeaterMotorRacing=false" "Max30" "ResultsDuration=10" "PreviewDuration=20" "PreviewEvents=4" "ResultPreviewEvents=1" "ShowEventType=true" "CloseBettingOffset=5" "HasRaceMarket=true" Location="default" InstalledBy="User" Channels="A"'''
    
    with open("start_default.bat", "w") as f:
        f.write("@echo off\n")
        f.write("echo Starting VisionViewer with default configuration...\n")
        f.write("echo Demo mode is DISABLED\n")
        f.write("echo.\n")
        f.write(command + "\n")
        f.write("pause\n")
    
    print("\nDEFAULT VISIONVIEWER COMMAND CREATED")
    print("=" * 45)
    print("File: start_default.bat")
    print("* Demo mode disabled")
    print("* Thoroughbreds enabled")
    print("* Standard timing settings")
    print("* Local server (127.0.0.1)")
    
    return command

def show_reset_summary():
    """Show summary of what was reset"""
    
    print("\n" + "=" * 60)
    print("CONFIGURATION RESET COMPLETE")
    print("=" * 60)
    print("✅ Demo mode DISABLED")
    print("✅ Debug mode reset to defaults")
    print("✅ Bernie Simulator configs reset")
    print("✅ GUI settings reset")
    print("✅ Default VisionViewer command created")
    print()
    print("NEXT STEPS:")
    print("1. Run: start_default.bat")
    print("2. Or use your original VisionViewer command")
    print("3. VisionViewer should no longer be stuck in demo mode")
    print()
    print("BACKUP FILES:")
    print("* All original configs backed up with timestamp")
    print("* You can restore them if needed")

def main():
    print("VSEKiron Configuration Reset Tool")
    print("=" * 50)
    print("This will reset configurations to defaults and disable demo mode")
    print()
    
    confirm = input("Continue with reset? (y/N): ").strip().lower()
    if confirm != 'y':
        print("Reset cancelled.")
        return
    
    print("\nStarting configuration reset...")
    print()
    
    try:
        # Reset all configurations
        reset_demo_config()
        reset_debug_config()
        reset_bernie_simulator_configs()
        reset_gui_config()
        create_default_visionviewer_command()
        
        show_reset_summary()
        
    except Exception as e:
        print(f"\nERROR during reset: {e}")
        print("Some configurations may not have been reset properly.")
        print("Check the backup files if you need to restore.")

if __name__ == "__main__":
    main()
