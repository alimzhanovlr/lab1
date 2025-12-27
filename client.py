import requests
import time

URL = "http://127.0.0.1:5000/"

start = time.time()
response = requests.get(URL)
end = time.time()

print("Status code:", response.status_code)
print("Response length (bytes):", len(response.text))
print("Response time (ms):", round((end - start) * 1000, 2))
