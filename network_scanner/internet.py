import urllib.request

def check_internet():
    try:
        urllib.request.urlopen("http://google.com", timeout=2)
        return "Internet Connected"
    except:
        return "No Internet"
