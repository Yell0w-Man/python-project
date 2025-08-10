import requests

# URL of the image
url = "https://httpbin.org/image/png"

# Downloading image and then saving it
image_data = requests.get(url).content
with open("downloaded_image.png", "wb") as file:
    file.write(image_data)

# Print success message
print("Image downloaded!")
print("Open it to reveal the world's least interesting stock photo")