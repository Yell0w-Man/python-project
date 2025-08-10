import requests


#task2
#///////
#define url
url = "https://httpbin.org/post"

data = {
    "username": "bami",
    "email": "bami@example.com"
}

response = requests.post(url, json=data)

#print message
print("POST complete")
print(f"server says: \"Welcome {data['email']}!\"")
print("warning: Your password is still '123456' .... HR is already crying")



# #task5
# //////
# Open the image 
with open("downloaded_image.png", "rb") as file:
    files = {'file': file}
    #upload image
    response = requests.post("https://httpbin.org/post", files=files)

# Print message
print("File upload : outbox_tray")
print("httpbin is now a proud owner of my masterpiece: download-image.png  (expect it to sell on ebay for $11.53)")
