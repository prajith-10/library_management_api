import requests

url = "http://127.0.0.1:5000/borrow"

# We are borrowing Book 1 for Student 1
borrow_data = {
    "student_id": 1,
    "book_id": 1
}

response = requests.post(url, json=borrow_data)

print("Status Code:", response.status_code)
print("Response:", response.json())