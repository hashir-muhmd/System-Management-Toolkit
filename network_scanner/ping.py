import os
import platform

def ping_host(ip):
    # Windows uses -n, others (Linux/Mac) use -c
    param = "-n" if platform.system().lower() == "windows" else "-c"
    response = os.system(f"ping {param} 1 {ip} > nul 2>&1")
    return f"{ip} is Online" if response == 0 else f"{ip} is Offline"
