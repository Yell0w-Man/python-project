import requests

# Open the image 
with open("downloaded_image.png", "rb") as file:
    files = {'file': file}
    #upload image
    response = requests.post("https://httpbin.org/post", files=files)

# Print message
print("File upload : outbox_tray")
print("httpbin is now a proud owner of my masterpiece: download_image.png  (expect it to sell on ebay for $11.53)")
