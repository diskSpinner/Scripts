import os
import socket
import platform
from concurrent.futures import ThreadPoolExecutor

def ping_host(ip):
    """Ping a single host to check if it's alive"""
    param = "-n 1" if platform.system().lower() == "windows" else "-c 1"
    
    command = f"ping {param} {ip}"
    response = os.system(command)
    
    # Return result (0 means success on most systems)
    if response == 0:
        return ip, True
    return ip, False

def local_network_scan():
    """Scan your local network for active devices"""
    print("=== Local Network Ping Scanner ===")
    print("WARNING: Only scan networks you own!\n")
    
    # Get your local IP to determine network range
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"Your IP: {local_ip}")
    
    # Extract network prefix (e.g., 192.168.1.x)
    network_prefix = ".".join(local_ip.split(".")[:-1])
    print(f"Scanning network: {network_prefix}.0/24\n")
    
    active_hosts = []
    
    # Scan first 10 IPs in the network (for demo purposes)
    ips_to_scan = [f"{network_prefix}.{i}" for i in range(1, 11)]
    
    print("Scanning...")
    with ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(ping_host, ips_to_scan)
        
        for ip, is_active in results:
            if is_active:
                active_hosts.append(ip)
                print(f"Active: {ip}")
            else:
                print(f"Inactive: {ip}")
    
    print(f"\nFound {len(active_hosts)} active hosts")
    return active_hosts

if __name__ == "__main__":
    local_network_scan()