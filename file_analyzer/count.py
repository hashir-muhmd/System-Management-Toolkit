import os

def count_files(path):
    if not os.path.exists(path):
        return "Invalid path!"
    return len([f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))])
