import os, hashlib

def hash_file(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()

def find_duplicates(path):
    if not os.path.exists(path):
        return "Invalid path!"

    seen, duplicates = {}, []
    for f in os.listdir(path):
        full = os.path.join(path, f)
        if os.path.isfile(full):
            h = hash_file(full)
            if h in seen:
                duplicates.append(f)
            else:
                seen[h] = f
    return duplicates if duplicates else "No duplicate files found."
