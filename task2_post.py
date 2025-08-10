import requests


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


