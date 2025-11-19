import psutil

def get_cpu_usage():
    return f"CPU Usage: {psutil.cpu_percent(interval=1)}%"
