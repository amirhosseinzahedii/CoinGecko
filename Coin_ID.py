import requests

url = "https://api.coingecko.com/api/v3/coins/list"

headers = {"x-cg-demo-api-key": "CG-eirfmDvQDqH8NvqZSu1RFBiu"}

response = requests.get(url, headers=headers)

print(response.json())