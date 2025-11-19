import psutil

def kill_process(pid):
    try:
        p = psutil.Process(pid)
        p.terminate()
        return f"Process {pid} terminated successfully"
    except Exception as e:
        return f"Error: {e}"
