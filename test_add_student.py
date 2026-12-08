import requests

url = "http://127.0.0.1:5000/students"

# The data we want to send to the server
student_data = {
    "name": "Prajith K",
    "email": "prajith@example.com"
}

# Send the POST request
response = requests.post(url, json=student_data)

print("Status Code:", response.status_code)
print("Response:", response.json())