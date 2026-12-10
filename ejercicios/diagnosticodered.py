import time
import requests

URLS = [
    "https://jsonplaceholder.typicode.com/users",
    "https://api.github.com",
    "https://dummyjson.com/users?limit=1",
    "https://www.google.com",
]

for url in URLS:
    inicio = time.perf_counter()
    try:
        r = requests.get(url, timeout=5)
        print(f"OK    {r.status_code}  {url}  ({time.perf_counter() - inicio:.1f}s)")
    except requests.RequestException as error:
        print(f"FALLO {type(error).__name__}  {url}")

print("requests", requests.__version__)