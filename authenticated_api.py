import os
import requests

api_key = os.getenv("API_KEY")

if not api_key:
    print("ERROR: Missing API key.")

else:
    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    print("Authorization header configured:")
    print("Bearer token present:", bool(api_key))

    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        headers=headers
    )

    print("Status:", response.status_code)

    if response.status_code == 200:
        print("API request successful!")
        print(response.json()["title"])
    else:
        print("API request failed.")

