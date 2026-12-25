from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen

urls = ["http://worker-a:8000","http://worker-b:8000"]
def fetch(url):
    with urlopen(url,timeout=10) as respone:
        return int(respone.read())

with ThreadPoolExecutor(max_workers=2) as pool:
    partials = list(pool.map(fetch, urls))

print("Partial Results: ", partials)
print("Totals: ", sum(partials))