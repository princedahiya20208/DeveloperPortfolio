import os
import requests
import json

url = "https://api.github.com/users/princedahiya20208"
response = requests.get(url)
print("Status:", response.status_code)

data = response.json()

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "response.json")

with open(file_path, "w") as f:
    json.dump(data, f, indent=4)

print("Name:", data.get("name"))
print("Public repos:", data.get("public_repos"))