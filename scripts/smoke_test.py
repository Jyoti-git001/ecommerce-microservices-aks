# check all my services are running after deployment

import requests

services = [
    ("user-service",    "http://localhost:5001/health"),
    ("product-service", "http://localhost:5002/health"),
    ("order-service",   "http://localhost:5003/health"),
    ("payment-service", "http://localhost:5004/health"),
]

print("Checking all services...\n")

for name, url in services:
    try:
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            print(f"{name} is running!")
        else:
            print(f"{name} has a problem - status {r.status_code}")
    except:
        print(f"Could not connect to {name}")
