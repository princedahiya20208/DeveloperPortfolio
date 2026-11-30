import requests
import json

url = https://github.com/princedahiya20208
response = requests.get(url)
print("Status:", response.status_code)

data = response.json()
with open("response.json", "w") as f:
    json.dump(data, f, indent=4)

print("Name:", data.get("name"))
print("Public repos:", data.get("public_repos"))