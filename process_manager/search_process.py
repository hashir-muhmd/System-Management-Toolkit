import psutil

def search_process(name):
    results = []
    for p in psutil.process_iter(['pid', 'name']):
        if name.lower() in p.info['name'].lower():
            results.append(p.info)
    return results
