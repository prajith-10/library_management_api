import requests

url = "http://127.0.0.1:5000/return"

# We want to return Book ID 1 (the one we borrowed earlier)
return_data = {
    "book_id": 1
}

response = requests.post(url, json=return_data)

print("Status Code:", response.status_code)
print("Response:", response.json())