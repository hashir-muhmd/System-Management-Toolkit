import json
import os

POD_FILE = "pods.json"

def load_pods():
    if not os.path.exists(POD_FILE):
        return {}
    with open(POD_FILE, "r") as f:
        return json.load(f)

def save_pods(pods):
    with open(POD_FILE, "w") as f:
        json.dump(pods, f, indent=4)
