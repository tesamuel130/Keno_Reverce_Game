#!/usr/bin/env python3
"""
VSEKiron Protocol Analyzer
Captures and analyzes the actual communication protocol used by VSEKiron client
"""

import socket
import struct
import threading
import time
import binascii
from datetime import datetime

class VisionProtocolAnalyzer:
    def __init__(self):
        self.running = False
        self.captured_data = []
        
    def start_analysis(self, target_ip="localhost"):
        """Start analyzing the Vision protocol"""
        self.running = True
        self.target_ip = target_ip
        
        print("VSEKiron Vision Protocol Analyzer")
        print("=" * 50)
        print(f"Monitoring traffic to/from {target_ip}")
        print("Looking for .NET Remoting and custom protocols...")
        
        # Monitor multiple ports that might be used
        ports_to_monitor = [
            80,    # HTTP
            8080,  # HTTP Alternative  
            8081,  # TCP Remoting
            9090,  # Custom
            1234,  # Custom
            5555,  # Custom
        ]
        
        threads = []
        for port in ports_to_monitor:
            thread = threading.Thread(target=self.monitor_port, args=(port,))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        try:
            print(f"\nMonitoring {len(ports_to_monitor)} ports...")
            print("Start VSEKiron client now...")
            print("Press Ctrl+C to stop analysis\n")
            
            while self.running:
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\nStopping protocol analysis...")
            self.running = False
            
        self.save_analysis()
    
    def monitor_port(self, port):
        """Monitor specific port for connections"""
        try:
            # Create server socket
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((self.target_ip, port))
            server_socket.listen(5)
            server_socket.settimeout(1.0)
            
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Listening on port {port}")
            
            while self.running:
                try:
                    client_socket, address = server_socket.accept()
                    print(f"\n🔗 CONNECTION on port {port} from {address}")
                    
                    # Handle connection in separate thread
                    conn_thread = threading.Thread(
                        target=self.handle_connection,
                        args=(client_socket, address, port)
                    )
                    conn_thread.daemon = True
                    conn_thread.start()
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        print(f"Port {port} error: {e}")
                        
        except Exception as e:
            if "Address already in use" not in str(e):
                print(f"Failed to bind port {port}: {e}")
    
    def handle_connection(self, client_socket, address, port):
        """Handle individual connection and analyze protocol"""
        try:
            print(f"📡 Analyzing connection on port {port}...")
            
            # Set timeout for receiving data
            client_socket.settimeout(5.0)
            
            # Receive initial data
            data = client_socket.recv(4096)
            
            if data:
                print(f"📦 Received {len(data)} bytes on port {port}")
                self.analyze_data(data, address, port, "RECEIVED")
                
                # Try to identify protocol type
                protocol_type = self.identify_protocol(data)
                print(f"🔍 Protocol type: {protocol_type}")
                
                # Send appropriate response based on protocol
                response = self.generate_response(data, protocol_type, port)
                if response:
                    client_socket.send(response)
                    print(f"📤 Sent {len(response)} bytes response")
                    self.analyze_data(response, address, port, "SENT")
                
                # Continue receiving data
                while self.running:
                    try:
                        more_data = client_socket.recv(4096)
                        if not more_data:
                            break
                        print(f"📦 Additional data: {len(more_data)} bytes")
                        self.analyze_data(more_data, address, port, "RECEIVED")
                    except socket.timeout:
                        break
                    except Exception:
                        break
            
        except socket.timeout:
            print(f"⏰ Connection timeout on port {port}")
        except Exception as e:
            print(f"❌ Connection error on port {port}: {e}")
        finally:
            client_socket.close()
            print(f"🔌 Connection closed on port {port}")
    
    def identify_protocol(self, data):
        """Identify the protocol type from data"""
        try:
            # Check for HTTP
            if data.startswith(b'GET ') or data.startswith(b'POST '):
                return "HTTP"
            
            # Check for .NET Remoting
            if b'.NET' in data or b'remoting' in data.lower():
                return ".NET_REMOTING"
            
            # Check for JSON
            if data.startswith(b'{') or b'"' in data:
                return "JSON"
            
            # Check for XML
            if data.startswith(b'<') or b'xml' in data.lower():
                return "XML"
            
            # Check for binary protocols
            if len(data) >= 4:
                # Check for common binary headers
                header = struct.unpack('>I', data[:4])[0]
                if header == 0x4E455400:  # "NET\0"
                    return ".NET_BINARY"
                elif header & 0xFF000000 == 0x00000000:
                    return "BINARY_PROTOCOL"
            
            # Check for Vision-specific markers
            data_str = data.decode('utf-8', errors='ignore').lower()
            if 'vision' in data_str or 'vse' in data_str or 'kiron' in data_str:
                return "VISION_PROTOCOL"
            
            return "UNKNOWN_BINARY"
            
        except Exception:
            return "UNKNOWN"
    
    def analyze_data(self, data, address, port, direction):
        """Analyze and log protocol data"""
        timestamp = datetime.now().isoformat()
        
        analysis = {
            'timestamp': timestamp,
            'address': str(address),
            'port': port,
            'direction': direction,
            'size': len(data),
            'hex': binascii.hexlify(data).decode('ascii'),
            'ascii': data.decode('utf-8', errors='ignore'),
            'protocol': self.identify_protocol(data)
        }
        
        self.captured_data.append(analysis)
        
        # Print analysis
        print(f"  📊 {direction} - {len(data)} bytes - {analysis['protocol']}")
        print(f"  🔤 ASCII: {analysis['ascii'][:100]}{'...' if len(analysis['ascii']) > 100 else ''}")
        print(f"  🔢 HEX: {analysis['hex'][:100]}{'...' if len(analysis['hex']) > 100 else ''}")
        print()
    
    def generate_response(self, request_data, protocol_type, port):
        """Generate appropriate response based on protocol"""
        try:
            if protocol_type == "HTTP":
                return self.generate_http_response(request_data)
            elif protocol_type == ".NET_REMOTING":
                return self.generate_remoting_response(request_data)
            elif protocol_type == "VISION_PROTOCOL":
                return self.generate_vision_response(request_data)
            elif protocol_type == "JSON":
                return self.generate_json_response(request_data)
            else:
                # Generic binary response
                return b'\x00\x01\x02\x03'  # Simple acknowledgment
                
        except Exception as e:
            print(f"Response generation error: {e}")
            return None
    
    def generate_http_response(self, request_data):
        """Generate HTTP response"""
        response_body = '{"status": "OK", "server": "VSE_Analyzer"}'
        response = f"""HTTP/1.1 200 OK\r
Content-Type: application/json\r
Content-Length: {len(response_body)}\r
Connection: close\r
\r
{response_body}"""
        return response.encode('utf-8')
    
    def generate_remoting_response(self, request_data):
        """Generate .NET Remoting response"""
        # Basic .NET Remoting acknowledgment
        return b'\x4E\x45\x54\x00\x01\x00\x00\x00'  # "NET" + version + success
    
    def generate_vision_response(self, request_data):
        """Generate Vision protocol response"""
        # Mock Vision protocol response
        return b'VSE_OK\x00\x01\x00\x00\x00'
    
    def generate_json_response(self, request_data):
        """Generate JSON response"""
        response = '{"success": true, "message": "Protocol analyzer response"}'
        return response.encode('utf-8')
    
    def save_analysis(self):
        """Save protocol analysis to file"""
        try:
            filename = f"protocol_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("VSEKiron Protocol Analysis Report\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Analysis Date: {datetime.now()}\n")
                f.write(f"Total Captured Packets: {len(self.captured_data)}\n\n")
                
                # Protocol summary
                protocols = {}
                for data in self.captured_data:
                    proto = data['protocol']
                    protocols[proto] = protocols.get(proto, 0) + 1
                
                f.write("Protocol Summary:\n")
                f.write("-" * 20 + "\n")
                for proto, count in protocols.items():
                    f.write(f"{proto}: {count} packets\n")
                f.write("\n")
                
                # Detailed analysis
                f.write("Detailed Packet Analysis:\n")
                f.write("-" * 30 + "\n")
                
                for i, data in enumerate(self.captured_data):
                    f.write(f"\nPacket #{i+1}:\n")
                    f.write(f"  Timestamp: {data['timestamp']}\n")
                    f.write(f"  Address: {data['address']}\n")
                    f.write(f"  Port: {data['port']}\n")
                    f.write(f"  Direction: {data['direction']}\n")
                    f.write(f"  Size: {data['size']} bytes\n")
                    f.write(f"  Protocol: {data['protocol']}\n")
                    f.write(f"  ASCII: {data['ascii'][:200]}\n")
                    f.write(f"  HEX: {data['hex'][:200]}\n")
                    f.write("-" * 50 + "\n")
            
            print(f"\n📄 Analysis saved to: {filename}")
            print(f"📊 Total packets captured: {len(self.captured_data)}")
            
            if self.captured_data:
                print("\n🎯 Next Steps:")
                print("1. Review the analysis file for protocol patterns")
                print("2. Implement server based on identified protocol")
                print("3. Use captured data to create proper responses")
            else:
                print("\n⚠️  No data captured. Possible reasons:")
                print("1. Client is in Demo Mode (no server communication)")
                print("2. Client connects to different ports/addresses")
                print("3. Client uses different communication method")
                
        except Exception as e:
            print(f"❌ Error saving analysis: {e}")

def main():
    analyzer = VisionProtocolAnalyzer()
    
    print("VSEKiron Vision Protocol Analyzer")
    print("This tool captures the actual communication protocol")
    print("used by the VSEKiron client.\n")
    
    target = input("Enter target IP (default: localhost): ").strip()
    if not target:
        target = "localhost"
    
    try:
        analyzer.start_analysis(target)
    except KeyboardInterrupt:
        print("\nAnalysis stopped by user")
    except Exception as e:
        print(f"Analysis error: {e}")

if __name__ == "__main__":
    main()
