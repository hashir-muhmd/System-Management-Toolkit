import psutil

def list_all_processes():
    processes = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        processes.append(p.info)
    return processes
