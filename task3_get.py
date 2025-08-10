import requests

url = "https://httpbin.org/headers"

# get request with header
response = requests.get(
    url,
    headers={'x-app-version': '42.0',
    'authorization': 'bearer pizzatoken'}
)

header = response.json()

# print header
print("My request is so fancy it wore a tuxedo")
print("Here are my headers:", header.get('headers'))
