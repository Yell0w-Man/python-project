import requests

# task-1
# /////////
url = "https://api.agify.io"
response = requests.get(
    url,
    params={"name" : "Bami"},
)

data = response.json()

print(f"Hello {data["name"]}!")
print(f"Agify says you're {data["age"]} years old")
print("Buh after debugging all day you feel like 80")




# task-3
# //////////
url = "https://httpbin.org/headers"
response = requests.get(
    url,
    headers={'x-app-version': '42.0',
    'authorization': 'bearer pizzatoken'}
)

header = response.json()

print("My request is so fancy it wore a tuxedo")
print("Here are my headers:", header.get('headers'))




# task-4
# ////////
# URL of the image
url = "https://httpbin.org/image/png"

# Downloading image and then saving it
image_data = requests.get(url).content
with open("downloaded_image.png", "wb") as file:
    file.write(image_data)

# Print success message
print("Image downloaded!")
print("Open it to reveal the world's least interesting stock photo")