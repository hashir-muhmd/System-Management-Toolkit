import psutil

def get_memory_usage():
    memory = psutil.virtual_memory()
    return f"Memory Usage: {memory.percent}%"
