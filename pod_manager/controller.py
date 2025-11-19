from .pod_store import load_pods, save_pods

def create_pod(name, cpu, ram):
    pods = load_pods()
    pods[name] = {"cpu": cpu, "ram": ram}
    save_pods(pods)
    return f"Pod '{name}' created."

def list_pods():
    pods = load_pods()
    return pods if pods else "No pods available."

def delete_pod(name):
    pods = load_pods()
    if name in pods:
        del pods[name]
        save_pods(pods)
        return f"Pod '{name}' deleted."
    return "Pod not found."
