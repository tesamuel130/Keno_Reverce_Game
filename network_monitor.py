#!/usr/bin/env python3
"""
Network Traffic Monitor for VSEKiron Client
Captures and analyzes network traffic to understand the protocol
"""

import socket
import struct
import threading
import time
from datetime import datetime

class NetworkMonitor:
    def __init__(self):
        self.running = False
        self.captured_packets = []
        
    def start_monitoring(self, target_ip="192.168.35.48"):
        """Start monitoring network traffic"""
        self.running = True
        self.target_ip = target_ip
        
        print(f"Starting network monitor for {target_ip}")
        print("Monitoring HTTP traffic on port 80...")
        
        # Create raw socket (requires admin privileges on Windows)
        try:
            # Monitor HTTP traffic
            http_thread = threading.Thread(target=self.monitor_http_traffic)
            http_thread.daemon = True
            http_thread.start()
            
            # Monitor TCP traffic
            tcp_thread = threading.Thread(target=self.monitor_tcp_traffic)
            tcp_thread.daemon = True
            tcp_thread.start()
            
            print("Network monitoring started. Press Ctrl+C to stop.")
            
            while self.running:
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\nStopping network monitor...")
            self.running = False
        except Exception as e:
            print(f"Monitor error: {e}")
            print("Note: This tool requires administrator privileges")
    
    def monitor_http_traffic(self):
        """Monitor HTTP traffic on port 80"""
        try:
            # Create socket to listen for HTTP connections
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((self.target_ip, 80))
            server_socket.listen(5)
            server_socket.settimeout(1.0)
            
            print(f"HTTP monitor listening on {self.target_ip}:80")
            
            while self.running:
                try:
                    client_socket, address = server_socket.accept()
                    print(f"\n[{datetime.now()}] HTTP Connection from {address}")
                    
                    # Handle the connection in a separate thread
                    client_thread = threading.Thread(
                        target=self.handle_http_connection, 
                        args=(client_socket, address)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        print(f"HTTP monitor error: {e}")
                        
        except Exception as e:
            print(f"Failed to start HTTP monitor: {e}")
    
    def handle_http_connection(self, client_socket, address):
        """Handle individual HTTP connection"""
        try:
            # Receive HTTP request
            request_data = client_socket.recv(4096).decode('utf-8', errors='ignore')
            
            if request_data:
                print(f"\n--- HTTP REQUEST from {address} ---")
                print(request_data)
                print("--- END REQUEST ---")
                
                # Log the request
                self.log_traffic("HTTP_REQUEST", address, request_data)
                
                # Send a basic HTTP response
                response = self.generate_http_response(request_data)
                client_socket.send(response.encode('utf-8'))
                
                print(f"\n--- HTTP RESPONSE to {address} ---")
                print(response)
                print("--- END RESPONSE ---")
                
        except Exception as e:
            print(f"Error handling HTTP connection: {e}")
        finally:
            client_socket.close()
    
    def monitor_tcp_traffic(self):
        """Monitor general TCP traffic"""
        try:
            # Listen on alternative ports that might be used
            ports_to_monitor = [8080, 8081, 8082, 9090]
            
            for port in ports_to_monitor:
                try:
                    tcp_thread = threading.Thread(
                        target=self.monitor_tcp_port, 
                        args=(port,)
                    )
                    tcp_thread.daemon = True
                    tcp_thread.start()
                except Exception as e:
                    print(f"Could not monitor port {port}: {e}")
                    
        except Exception as e:
            print(f"TCP monitor error: {e}")
    
    def monitor_tcp_port(self, port):
        """Monitor specific TCP port"""
        try:
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((self.target_ip, port))
            server_socket.listen(5)
            server_socket.settimeout(1.0)
            
            print(f"TCP monitor listening on {self.target_ip}:{port}")
            
            while self.running:
                try:
                    client_socket, address = server_socket.accept()
                    print(f"\n[{datetime.now()}] TCP Connection on port {port} from {address}")
                    
                    # Receive data
                    data = client_socket.recv(4096)
                    if data:
                        print(f"TCP Data on port {port}: {data}")
                        self.log_traffic(f"TCP_{port}", address, data)
                    
                    client_socket.close()
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        print(f"TCP port {port} error: {e}")
                        
        except Exception as e:
            print(f"Failed to monitor TCP port {port}: {e}")
    
    def generate_http_response(self, request):
        """Generate appropriate HTTP response based on request"""
        lines = request.split('\n')
        if not lines:
            return self.get_default_response()
        
        request_line = lines[0].strip()
        parts = request_line.split(' ')
        
        if len(parts) < 2:
            return self.get_default_response()
        
        method = parts[0]
        path = parts[1]
        
        print(f"Processing {method} {path}")
        
        # Route based on path
        if '/api/events' in path:
            return self.get_events_response()
        elif '/api/event' in path:
            return self.get_event_details_response()
        elif '/api/results' in path:
            return self.get_results_response()
        elif '/health' in path:
            return self.get_health_response()
        else:
            return self.get_default_response()
    
    def get_events_response(self):
        """Generate events list response"""
        json_response = '''
        {
            "success": true,
            "events": [
                {
                    "id": "EVT_001",
                    "gameType": "Thoroughbreds",
                    "track": "PalmRidge_TB",
                    "eventTime": "2025-01-01T15:00:00",
                    "runners": 8,
                    "status": "Open"
                }
            ],
            "timestamp": "2025-01-01T14:00:00"
        }
        '''
        return self.format_http_response(json_response)
    
    def get_event_details_response(self):
        """Generate event details response"""
        json_response = '''
        {
            "success": true,
            "event": {
                "id": "EVT_001",
                "gameType": "Thoroughbreds",
                "track": "PalmRidge_TB",
                "runners": [
                    {"id": 1, "name": "Runner 1", "odds": 3.5},
                    {"id": 2, "name": "Runner 2", "odds": 4.2}
                ]
            }
        }
        '''
        return self.format_http_response(json_response)
    
    def get_results_response(self):
        """Generate results response"""
        json_response = '''
        {
            "success": true,
            "results": [
                {"runnerId": 1, "position": 1, "finishTime": "1:35.42"},
                {"runnerId": 2, "position": 2, "finishTime": "1:35.89"}
            ]
        }
        '''
        return self.format_http_response(json_response)
    
    def get_health_response(self):
        """Generate health check response"""
        json_response = '''
        {
            "status": "OK",
            "server": "VSEKiron Monitor",
            "timestamp": "2025-01-01T14:00:00"
        }
        '''
        return self.format_http_response(json_response)
    
    def get_default_response(self):
        """Generate default response"""
        json_response = '{"error": "Not Found"}'
        return self.format_http_response(json_response, status_code=404)
    
    def format_http_response(self, json_content, status_code=200):
        """Format HTTP response"""
        status_text = "OK" if status_code == 200 else "Not Found"
        
        response = f"""HTTP/1.1 {status_code} {status_text}\r
Content-Type: application/json\r
Content-Length: {len(json_content)}\r
Access-Control-Allow-Origin: *\r
Connection: close\r
\r
{json_content}"""
        
        return response
    
    def log_traffic(self, traffic_type, address, data):
        """Log captured traffic"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "type": traffic_type,
            "address": str(address),
            "data": str(data)[:1000]  # Limit data size
        }
        self.captured_packets.append(log_entry)
        
        # Save to file
        try:
            with open("network_traffic.log", "a", encoding='utf-8') as f:
                f.write(f"{log_entry['timestamp']} - {traffic_type} from {address}\n")
                f.write(f"Data: {str(data)[:500]}...\n\n")
        except Exception as e:
            print(f"Logging error: {e}")
    
    def save_analysis(self):
        """Save traffic analysis"""
        try:
            with open("traffic_analysis.txt", "w", encoding='utf-8') as f:
                f.write("VSEKiron Network Traffic Analysis\n")
                f.write("=" * 40 + "\n\n")
                
                for packet in self.captured_packets:
                    f.write(f"Time: {packet['timestamp']}\n")
                    f.write(f"Type: {packet['type']}\n")
                    f.write(f"Address: {packet['address']}\n")
                    f.write(f"Data: {packet['data']}\n")
                    f.write("-" * 40 + "\n")
                    
            print(f"Analysis saved to traffic_analysis.txt ({len(self.captured_packets)} packets)")
        except Exception as e:
            print(f"Save error: {e}")

def main():
    monitor = NetworkMonitor()
    
    try:
        # You can change the target IP here
        monitor.start_monitoring("192.168.35.48")
    except KeyboardInterrupt:
        print("\nShutting down monitor...")
    finally:
        monitor.save_analysis()

if __name__ == "__main__":
    print("VSEKiron Network Traffic Monitor")
    print("This tool captures network traffic to analyze the protocol")
    print("Note: Requires administrator privileges on Windows")
    print()
    main()
