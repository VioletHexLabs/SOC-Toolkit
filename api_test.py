import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

print(response.status_code)

data = response.json()

print("Post ID:", data["id"])
print("Title:", data["title"])
print("Body:", data["body"])
if response.status_code == 200:
    print("API connection successful!")
else:
    print("API connection failed!")
