import os

def large_files(path, size_mb):
    if not os.path.exists(path):
        return "Invalid path!"

    large = []
    for f in os.listdir(path):
        full = os.path.join(path, f)
        if os.path.isfile(full) and os.path.getsize(full) >= size_mb * 1024 * 1024:
            large.append(f)
    return large if large else "No large files found."
