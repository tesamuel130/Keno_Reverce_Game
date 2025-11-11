#!/usr/bin/env python3
"""
VLog Format Generator
Creates race data in the exact format expected by VisionViewer based on vlog analysis
"""

import json
import random
import time
from datetime import datetime, timedelta

def generate_runner_names():
    """Generate realistic runner names like those in the vlog"""
    first_names = [
        "Rebeka", "Letti", "Letizia", "Dacie", "Dorice", "Orelia", "Madelena", "Olwen", 
        "Julienne", "Clotilda", "Georgianna", "Karlotte", "Isabella", "Francesca", 
        "Valentina", "Gabriella", "Anastasia", "Seraphina"
    ]
    
    last_names = [
        "Freddi", "Brittan", "Mallissa", "Elana", "Rubi", "Arabella", "Ailina", "Adda",
        "Batsheva", "Lucine", "Eleonore", "Farah", "Montenegro", "Castellano",
        "Benedetti", "Rossini", "Lombardi", "Santoro"
    ]
    
    names = []
    for i in range(10):
        first = random.choice(first_names)
        last = random.choice(last_names)
        names.append(f"{first} {last}")
    
    return names

def calculate_odds_for_winner(winner_position, total_runners=8):
    """Calculate realistic odds with the specified winner having best odds"""
    
    # Base odds for each position (higher = worse odds)
    base_odds = [3.5, 4.2, 5.8, 8.1, 13.6, 16.4, 21.4, 28.3]
    
    # Adjust so winner has the best odds
    odds = base_odds.copy()
    
    # Make winner the favorite (lowest odds)
    winner_odds = 2.8 + random.uniform(-0.5, 0.5)
    odds[winner_position - 1] = winner_odds
    
    # Adjust other odds to be higher
    for i in range(len(odds)):
        if i != winner_position - 1:
            odds[i] = odds[i] + random.uniform(-2.0, 4.0)
            if odds[i] < winner_odds + 1.0:  # Ensure winner has best odds
                odds[i] = winner_odds + 1.0 + random.uniform(0.5, 2.0)
    
    return odds

def generate_exacta_odds(runner_count=8):
    """Generate exacta odds in vlog format"""
    exacta_data = {}
    
    for i in range(1, min(13, runner_count * 2)):  # Generate 12 combinations like vlog
        # Pick two different runners
        p1 = random.randint(1, runner_count)
        p2 = random.randint(1, runner_count)
        while p2 == p1:
            p2 = random.randint(1, runner_count)
        
        # Generate odds (20-250 range like vlog)
        odds = random.randint(20, 250)
        
        exacta_data[str(i)] = {
            "Best": {
                "Selection": f"{p1}-{p2}",
                "Odds": str(odds)
            },
            "Worst": {
                "Selection": f"{p2}-{p1}", 
                "Odds": str(odds + random.randint(50, 200))
            }
        }
    
    return exacta_data

def generate_race_event(winner_position, race_number=7000, game_type="HarnessRacing"):
    """Generate complete race event in vlog format"""
    
    runner_names = generate_runner_names()
    win_odds = calculate_odds_for_winner(winner_position, len(runner_names))
    
    # Calculate favorites (1=best, higher=worse)
    fav_order = sorted(range(len(win_odds)), key=lambda i: win_odds[i])
    favorites = [0] * len(win_odds)
    for i, pos in enumerate(fav_order):
        favorites[pos] = i + 1
    
    # Event header
    event_time = datetime.now() + timedelta(minutes=5)
    event = {
        "ID": race_number + 600000,
        "Type": game_type,
        "Time": event_time.strftime("%Y-%m-%d %H:%M:%S"),
        "Number": str(race_number),
        "Name": "Custom Track (Day)" if game_type == "HarnessRacing" else "Custom Derby Track",
        "Duration": 82 if game_type == "HarnessRacing" else 95,
        "Distance": 800 if game_type == "HarnessRacing" else 1000,
        "TrackID": 2 if game_type == "HarnessRacing" else 1,
        "ScheduleID": "6133361894",
        "PlacePaysOn": 2
    }
    
    # Generate entries
    entries = {}
    for i in range(len(runner_names)):
        draw = i + 1
        runner_id = 50 + i * 10
        
        # Calculate place odds (typically 1/3 of win odds)
        place_odds = round(win_odds[i] / 3, 2)
        
        entries[str(draw)] = {
            "Draw": draw,
            "ID": runner_id,
            "Name": runner_names[i],
            "Fav": favorites[i],
            "Win": f"{win_odds[i]:.2f}",
            "Place": f"{place_odds:.2f}",
            "Place2": f"{place_odds:.2f}",
            "Place3": f"{place_odds:.2f}",
            "Show": f"{place_odds:.2f}"
        }
    
    # Generate market data
    market = {
        "Exacta": generate_exacta_odds(len(runner_names))
    }
    
    return {
        "event": event,
        "entries": entries,
        "market": market
    }

def create_vlog_format_config(winner_position, race_number=7000, game_type="HarnessRacing"):
    """Create configuration file in vlog format"""
    
    race_data = generate_race_event(winner_position, race_number, game_type)
    
    # Format like vlog structure
    vlog_content = f"""# Generated Race Configuration - Winner: Runner #{winner_position}
# Game Type: {game_type}
# Race Number: {race_number}

event {{
    ID={race_data['event']['ID']} Type="{race_data['event']['Type']}" Time="{race_data['event']['Time']}" Number="{race_data['event']['Number']}" Name="{race_data['event']['Name']}" Duration={race_data['event']['Duration']} Distance={race_data['event']['Distance']} TrackID={race_data['event']['TrackID']} ScheduleID="{race_data['event']['ScheduleID']}" PlacePaysOn={race_data['event']['PlacePaysOn']}
    
    Entry {{
"""
    
    # Add entries
    for draw, entry in race_data['entries'].items():
        vlog_content += f"""        {draw} {{
            Draw={entry['Draw']} ID={entry['ID']} Name="{entry['Name']}" Fav={entry['Fav']} Win="{entry['Win']}" Place="{entry['Place']}" Place2="{entry['Place2']}" Place3="{entry['Place3']}" Show="{entry['Show']}"
        }}
"""
    
    vlog_content += "    }\n"
    
    # Add market data
    vlog_content += "    Market {\n        Exacta {\n"
    for i, exacta in race_data['market']['Exacta'].items():
        vlog_content += f"""            {i} {{
                Best {{
                    Selection="{exacta['Best']['Selection']}" Odds="{exacta['Best']['Odds']}"
                }}
                Worst {{
                    Selection="{exacta['Worst']['Selection']}" Odds="{exacta['Worst']['Odds']}"
                }}
            }}
"""
    
    vlog_content += "        }\n    }\n}\n"
    
    return vlog_content, race_data

def generate_demo_event_file(winner_position, race_number=7000, game_type="HarnessRacing"):
    """Generate demo event file for VisionViewer"""
    
    vlog_content, race_data = create_vlog_format_config(winner_position, race_number, game_type)
    
    # Save vlog format file
    filename = f"demo_race_{race_number}_winner_{winner_position}.vlog"
    with open(filename, 'w') as f:
        f.write(vlog_content)
    
    # Also create JSON version for easier manipulation
    json_filename = f"demo_race_{race_number}_winner_{winner_position}.json"
    with open(json_filename, 'w') as f:
        json.dump(race_data, f, indent=2)
    
    return filename, json_filename, race_data

def create_server_response_format(winner_position, race_number=7000):
    """Create data in the exact server response format from vlog"""
    
    race_data = generate_race_event(winner_position, race_number)
    
    # Format exactly like the server response in vlog
    server_response = {
        "ID": race_data['event']['ID'],
        "Type": race_data['event']['Type'],
        "Time": race_data['event']['Time'],
        "Number": race_data['event']['Number'],
        "Name": race_data['event']['Name'],
        "Duration": race_data['event']['Duration'],
        "Distance": race_data['event']['Distance'],
        "TrackID": race_data['event']['TrackID'],
        "ScheduleID": race_data['event']['ScheduleID'],
        "PlacePaysOn": race_data['event']['PlacePaysOn'],
        "Entry": race_data['entries'],
        "Market": race_data['market']
    }
    
    return server_response

def main():
    print("VLog Format Generator")
    print("=" * 50)
    print("Creates race data in exact VisionViewer vlog format")
    print()
    
    while True:
        print("VLOG FORMAT OPTIONS:")
        print("1. Generate Harness Racing event (winner specified)")
        print("2. Generate Thoroughbred Racing event (winner specified)")
        print("3. Generate server response format")
        print("4. Create demo event file")
        print("5. Analyze current vlog structure")
        print("6. Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice in ["1", "2"]:
            game_type = "HarnessRacing" if choice == "1" else "DashingDerby"
            winner = int(input("Enter winner position (1-8): ").strip() or "1")
            race_num = int(input("Enter race number: ").strip() or "7000")
            
            vlog_content, race_data = create_vlog_format_config(winner, race_num, game_type)
            
            print(f"\nGenerated {game_type} race #{race_num} with winner #{winner}")
            print("\nSample output:")
            print(vlog_content[:500] + "...")
            
            # Show winner details
            winner_entry = race_data['entries'][str(winner)]
            print(f"\nWinner Details:")
            print(f"  Name: {winner_entry['Name']}")
            print(f"  Win Odds: {winner_entry['Win']}")
            print(f"  Favorite: #{winner_entry['Fav']}")
            
        elif choice == "3":
            winner = int(input("Enter winner position (1-8): ").strip() or "1")
            race_num = int(input("Enter race number: ").strip() or "7000")
            
            response = create_server_response_format(winner, race_num)
            
            filename = f"server_response_{race_num}.json"
            with open(filename, 'w') as f:
                json.dump(response, f, indent=2)
            
            print(f"\nServer response format saved to: {filename}")
            print(f"Winner: Runner #{winner}")
            
        elif choice == "4":
            winner = int(input("Enter winner position (1-8): ").strip() or "1")
            race_num = int(input("Enter race number: ").strip() or "7000")
            game_type = input("Game type (HarnessRacing/DashingDerby): ").strip() or "HarnessRacing"
            
            vlog_file, json_file, race_data = generate_demo_event_file(winner, race_num, game_type)
            
            print(f"\nDemo event files created:")
            print(f"  VLog format: {vlog_file}")
            print(f"  JSON format: {json_file}")
            print(f"  Winner: Runner #{winner} - {race_data['entries'][str(winner)]['Name']}")
            
        elif choice == "5":
            print("\nVLOG STRUCTURE ANALYSIS:")
            print("=" * 40)
            print("Event Format:")
            print("  ID=number Type=\"string\" Time=\"YYYY-MM-DD HH:MM:SS\"")
            print("  Number=\"string\" Name=\"string\" Duration=number")
            print("  Distance=number TrackID=number")
            print()
            print("Entry Format:")
            print("  Draw=number ID=number Name=\"string\" Fav=number")
            print("  Win=\"decimal\" Place=\"decimal\"")
            print()
            print("Market Format:")
            print("  Exacta { 1 { Best { Selection=\"1-2\" Odds=\"20\" } } }")
            
        elif choice == "6":
            print("\nGoodbye!")
            break
        
        else:
            print("Invalid choice! Please enter 1-6")
        
        print()

def create_mock_server_data(winner_position):
    """Create mock server data that matches vlog format exactly"""

    # Generate race data
    race_data = generate_race_event(winner_position, 8000, "HarnessRacing")

    # Format as server command data (like line 551 in vlog)
    server_data = f"""Server: Received Command Data ({random.randint(30000, 40000)} Bytes)
Server: Received Command
Server: Deserialized Event: ID={race_data['event']['ID']}

event {{
    ID={race_data['event']['ID']} Type="{race_data['event']['Type']}" Time="{race_data['event']['Time']}" Number="{race_data['event']['Number']}" Name="{race_data['event']['Name']}" Duration={race_data['event']['Duration']} Distance={race_data['event']['Distance']} TrackID={race_data['event']['TrackID']} ScheduleID="{race_data['event']['ScheduleID']}" PlacePaysOn={race_data['event']['PlacePaysOn']}
    Entry {{"""

    # Add all entries
    for draw, entry in race_data['entries'].items():
        server_data += f"""
        {draw} {{
            Draw={entry['Draw']} ID={entry['ID']} Name="{entry['Name']}" Fav={entry['Fav']} Win="{entry['Win']}" Place="{entry['Place']}" Place2="{entry['Place2']}" Place3="{entry['Place3']}" Show="{entry['Show']}"
        }}"""

    server_data += """
    }
    Market {
        Exacta {"""

    # Add market data
    for i, exacta in race_data['market']['Exacta'].items():
        server_data += f"""
            {i} {{
                Best {{
                    Selection="{exacta['Best']['Selection']}" Odds="{exacta['Best']['Odds']}"
                }}
                Worst {{
                    Selection="{exacta['Worst']['Selection']}" Odds="{exacta['Worst']['Odds']}"
                }}
            }}"""

    server_data += """
        }
    }
}"""

    return server_data, race_data

if __name__ == "__main__":
    main()
