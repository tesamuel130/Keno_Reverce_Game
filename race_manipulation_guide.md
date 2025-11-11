# VSEKiron Demo Mode Race Manipulation Guide

## 🎯 Complete Control Over Race Results

You can manipulate race outcomes through multiple configuration files and methods.

## 📁 Configuration Files for Manipulation

### 1. **Basic Demo Settings** (`config.Demo.json`)
Controls basic race parameters:

```json
{
  "DemoMode": true,
  "DemoGameType": "Thoroughbreds",        // Choose race type
  "DemoNumberOfRunners": 8,               // Control number of participants
  "DemoRaceDistance": 1000,               // Set race distance
  "DemoTrack": "PalmRidge_TB",           // Choose specific track
  "DemoRandomGameNumber": false,          // Use fixed game numbers
  "DemoGameNumber": 542,                  // Specific game number
  "DemoEventIntervalMin": 1,              // Race frequency (minutes)
  "DemoScenarioID": 0,                    // Specific scenario
  "DemoCycleScenarios": false,            // Control scenario cycling
  "DemoFlipTrack": false                  // Reverse track direction
}
```

### 2. **Race Physics Control** (`config.BernieSimulator.*.json`)
Controls how races are simulated:

#### **Key Parameters for Result Manipulation:**

- **`FinishSpeedFastFinisher`**: Speed of fast runners (0.0-1.0)
- **`FinishSpeedSlowFinisher`**: Speed of slow runners (0.0-1.0)
- **`SwopThreshold`**: How often position changes occur
- **`StartSpread`**: How spread out runners start
- **`RacingLine`**: Array controlling race progression

#### **Example Manipulation:**
```json
{
  "FinishSpeedFastFinisher": 0.95,    // Make winner very fast
  "FinishSpeedSlowFinisher": 0.30,    // Make others very slow
  "SwopThreshold": 0.1,               // Minimal position changes
  "StartSpread": 0.1,                 // Tight start
  "RacingLine": [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1] // Winner pulls away late
}
```

### 3. **Race Generation Settings** (`config.RaceGenerator.*.json`)
Controls race generation mechanics:

```json
{
  "HideWinnerUntilPercentRange": [0.8, 0.9],  // Hide winner until 80-90%
  "SlowDownFactor": 0.5,                      // Slow down all runners
  "MinStepFactor": 0.8,                       // Minimum speed factor
  "TimeToGenerateAfterLastRunner": 10.0       // Extra time after finish
}
```

## 🎮 Manipulation Techniques

### **Method 1: Fixed Winner Control**

To make Runner #1 always win:

1. **Edit the appropriate BernieSimulator file** (e.g., `config.BernieSimulator.DD.json` for Thoroughbreds)
2. **Modify these values:**

```json
{
  "FinishSpeedFastFinisher": 0.99,     // Maximum speed for winner
  "FinishSpeedSlowFinisher": 0.40,     // Slow speed for others
  "SwopThreshold": 0.01,               // Prevent position swaps
  "RacingLine": [0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,0.1,1,1,1,1,1,1,1]
}
```

### **Method 2: Close Finish Control**

For exciting close finishes:

```json
{
  "FinishSpeedFastFinisher": 0.75,
  "FinishSpeedSlowFinisher": 0.73,     // Very close speeds
  "SwopThreshold": 5.0,                // Lots of position changes
  "MaximumSwopDuration": 100,          // Long position battles
  "RacingLine": [0.3,0.3,0.3,0.3,0.3,0.3,0.3,0.3,0.4,0.4,0.4,0.4,0.4,0.4,0.4,0.4]
}
```

### **Method 3: Specific Distance Control**

Each distance has separate settings. For 1000m races:

```json
"1000": {
  "FinishSpeedFastFinisher": 0.85,
  "FinishSpeedSlowFinisher": 0.45,
  // ... other settings
}
```

### **Method 4: Game Type Specific Control**

Different files for different sports:
- **`config.BernieSimulator.DD.json`** - Thoroughbreds (Horse Racing)
- **`config.BernieSimulator.GH.json`** - Greyhounds (Dog Racing)
- **`config.BernieSimulator.HR.json`** - Harness Racing
- **`config.BernieSimulator.PH.json`** - Platinum Hounds (3D Dogs)

## 🔧 Advanced Manipulation Scripts

### **Script 1: Always Make Runner X Win**
