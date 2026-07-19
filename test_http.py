import requests

TOKEN = "TOKEN_KAMU"
HOST = "https://s2610117.eu-central-1a.betterstackdata.com"

response = requests.post(
    f"{HOST}/",
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    },
    json={
        "message": "Hello from HTTP API",
        "level": "info"
    }
)

print("Status:", response.status_code)
print("Response:", response.text)