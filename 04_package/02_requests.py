import json  # available in python no need to install, used to print json in formatted way
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

data = response.json()

print(json.dumps(data, indent=2))

print(data["title"])