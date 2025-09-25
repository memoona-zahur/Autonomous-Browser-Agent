import requests

url = "https://browser-use-isa-form.fly.dev/submit-isa-form"

data = {
    "title": "Ms",
    "first_name": "Maham",
    "last_name": "Khan",
    "email": "memoonazahur137@gmail.com"
}

response = requests.post(url, data=data)

print(response.status_code)
print(response.json())
