import os

api_key = os.getenv("API_KEY")

if not api_key:
    print("ERROR: API key is missing.")
    print("Please configure your environment.")
else:
    print("API key successfully loaded.")
    print("Ready to communicate with API.")
