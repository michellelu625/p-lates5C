import requests
import json

url = "https://api-prd.sodexomyway.net/v0.2/data/menu/13147001/15258?date=2025-11-13"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Api-Key": "68717828-b754-420d-9488-4c37cb7d7ef7",
    "Origin": "https://hmc.sodexomyway.com",
    "Referer": "https://hmc.sodexomyway.com/",
}

response = requests.get(url, headers=headers)
response.raise_for_status()

data = response.json()
print(json.dumps(data, indent=2))

