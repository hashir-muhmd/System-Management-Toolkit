import os, platform

def scan_network():
    param = "-n" if platform.system().lower() == "windows" else "-c"
    active = []
    for i in range(1, 20):
        ip = f"192.168.1.{i}"
        if os.system(f"ping {param} 1 {ip} > nul 2>&1") == 0:
            active.append(ip)
    return active
