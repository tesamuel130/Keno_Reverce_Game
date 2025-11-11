#!/usr/bin/env python3
"""
Local Race Server
Provides race data in exact VisionViewer format based on vlog analysis
Serves data on 127.0.0.1 to override external server
"""

import socket
import threading
import json
import time
import random
from datetime import datetime, timedelta
from vlog_format_generator import generate_race_event, create_mock_server_data

class RaceServer:
    def __init__(self, host='127.0.0.1', port=8080):
        self.host = host
        self.port = port
        self.winner_position = 1
        self.race_number = 8000
        self.game_type = "HarnessRacing"
        self.running = False
        
    def set_winner(self, position):
        """Set which runner should win"""
        self.winner_position = position
        print(f"Winner set to Runner #{position}")
        
    def set_race_type(self, race_type):
        """Set race type (HarnessRacing, DashingDerby, etc.)"""
        self.game_type = race_type
        print(f"Race type set to {race_type}")
        
    def generate_race_response(self):
        """Generate race data response in vlog format"""
        
        server_data, race_data = create_mock_server_data(self.winner_position)
        
        # Format as HTTP response
        response_body = server_data
        
        http_response = f"""HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: {len(response_body)}
Connection: close

{response_body}"""
        
        return http_response.encode('utf-8'), race_data
        
    def handle_client(self, client_socket, address):
        """Handle client connection"""
        try:
            # Receive request
            request = client_socket.recv(4096).decode('utf-8')
            print(f"Request from {address}: {request[:100]}...")
            
            # Generate race response
            response, race_data = self.generate_race_response()
            
            # Send response
            client_socket.send(response)
            
            # Log the race details
            winner_entry = race_data['entries'][str(self.winner_position)]
            print(f"Sent race #{self.race_number} - Winner: #{self.winner_position} ({winner_entry['Name']}) - Odds: {winner_entry['Win']}")
            
            # Increment race number for next race
            self.race_number += 1
            
        except Exception as e:
            print(f"Error handling client {address}: {e}")
        finally:
            client_socket.close()
            
    def start_server(self):
        """Start the race server"""
        self.running = True
        
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            server_socket.bind((self.host, self.port))
            server_socket.listen(5)
            
            print(f"Race Server started on {self.host}:{self.port}")
            print(f"Current winner: Runner #{self.winner_position}")
            print(f"Race type: {self.game_type}")
            print("Waiting for VisionViewer connections...")
            
            while self.running:
                try:
                    client_socket, address = server_socket.accept()
                    print(f"Connection from {address}")
                    
                    # Handle client in separate thread
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, address)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                    
                except socket.error as e:
                    if self.running:
                        print(f"Socket error: {e}")
                        
        except Exception as e:
            print(f"Server error: {e}")
        finally:
            server_socket.close()
            print("Race Server stopped")
            
    def stop_server(self):
        """Stop the race server"""
        self.running = False

def create_visionviewer_command(winner_position, race_type="HarnessRacing"):
    """Create VisionViewer command that uses local server"""
    
    # Enable the correct race type
    race_enables = {
        "HarnessRacing": 'Enable_HarnessRacing=true Enable_DashingDerby=false Enable_SteepleChase=false',
        "DashingDerby": 'Enable_DashingDerby=true Enable_HarnessRacing=false Enable_SteepleChase=false',
        "SteepleChase": 'Enable_SteepleChase=true Enable_DashingDerby=false Enable_HarnessRacing=false'
    }
    
    enables = race_enables.get(race_type, race_enables["HarnessRacing"])
    
    command = f'''start VisionViewer.exe Server="127.0.0.1:8080" Racing "{enables}" "Enable_PlatinumHounds=false" "Enable_MotorRacing=false" "Enable_HorsesEqual=false" "Enable_CycleRacing=false" "Enable_SpeedSkating=false" "Enable_SingleSeaterMotorRacing=false" "Debug" "Max30" "ResultsDuration=15" "PreviewDuration=12" "PreviewEvents=5" "ResultPreviewEvents=1" "FootballPreviewEvents=0" "FootballResultPreviewEvents=0" "ShowEventType=true" "CloseBettingOffset=5" "HasRaceMarket=false" Location="gs_kg_HSRacing" InstalledBy="Soyas" PreRecFootballShowBrandLogo PreRecFootballLeagueShowBrandLogo Channels="A"'''
    
    return command

def interactive_server_control():
    """Interactive control for the race server"""
    
    server = RaceServer()
    
    # Start server in background thread
    server_thread = threading.Thread(target=server.start_server)
    server_thread.daemon = True
    server_thread.start()
    
    time.sleep(1)  # Let server start
    
    print("\nRace Server Control Panel")
    print("=" * 50)
    
    while True:
        print("\nSERVER CONTROL OPTIONS:")
        print("1. Set winner (1-8)")
        print("2. Set race type")
        print("3. Generate VisionViewer command")
        print("4. Show current settings")
        print("5. Stop server and exit")
        
        choice = input("\nEnter choice (1-5): ").strip()
        
        if choice == "1":
            try:
                winner = int(input("Enter winner position (1-8): ").strip())
                if 1 <= winner <= 8:
                    server.set_winner(winner)
                else:
                    print("Winner must be between 1 and 8")
            except ValueError:
                print("Invalid number")
                
        elif choice == "2":
            print("Race types:")
            print("1. HarnessRacing")
            print("2. DashingDerby (Thoroughbreds)")
            print("3. SteepleChase")
            
            race_choice = input("Enter choice (1-3): ").strip()
            race_types = {"1": "HarnessRacing", "2": "DashingDerby", "3": "SteepleChase"}
            
            if race_choice in race_types:
                server.set_race_type(race_types[race_choice])
            else:
                print("Invalid choice")
                
        elif choice == "3":
            command = create_visionviewer_command(server.winner_position, server.game_type)
            
            print("\nVisionViewer Command:")
            print("=" * 60)
            print(command)
            print("=" * 60)
            print("\nCopy this command and run it to connect to local server")
            
            # Save to batch file
            with open("start_local_server.bat", "w") as f:
                f.write("@echo off\n")
                f.write("echo Starting VisionViewer with local race server...\n")
                f.write(command + "\n")
                f.write("pause\n")
            
            print("Command also saved to: start_local_server.bat")
            
        elif choice == "4":
            print(f"\nCurrent Settings:")
            print(f"  Server: {server.host}:{server.port}")
            print(f"  Winner: Runner #{server.winner_position}")
            print(f"  Race Type: {server.game_type}")
            print(f"  Next Race: #{server.race_number}")
            print(f"  Status: {'Running' if server.running else 'Stopped'}")
            
        elif choice == "5":
            print("Stopping server...")
            server.stop_server()
            break
            
        else:
            print("Invalid choice")

def main():
    print("Local Race Server")
    print("=" * 50)
    print("Provides race data in VisionViewer vlog format")
    print("Allows complete control over race winners")
    print()
    
    try:
        interactive_server_control()
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
