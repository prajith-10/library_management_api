import requests

url = "http://127.0.0.1:5000/books"

# The data we want to send to the server
book_data = {
    "title": "Twilight",
    "author": "Blinder"
}

# Send the POST request
response = requests.post(url, json=book_data)

print("Status Code:", response.status_code)
print("Response:", response.json())