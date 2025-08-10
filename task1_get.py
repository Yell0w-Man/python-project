import requests

url = "https://api.agify.io"
response = requests.get(
    url,
    params={"name" : "Bami"},
)

data = response.json()

# print message
print(f"Hello {data["name"]}!")
print(f"Agify says you're {data["age"]} years old")
print("Buh after debugging all day you feel like 80")

