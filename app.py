from flask import Flask, jsonify,request
from models import db, Student,Book# This imports from the file you just finished!

app = Flask(__name__)
# Configure the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize the database with the app
db.init_app(app)

# Create the database tables
with app.app_context():
    db.create_all()
    print("Database and tables created successfully!")

# A simple test route
@app.route('/')
def home():
    return jsonify({"message": "Library API is running!"})

@app.route('/students', methods=['POST'])
def add_student():
    # 1. Get the JSON data sent by the user
    data = request.get_json()
    
    # 2. Check if the user actually provided a name and email
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({"error": "Please provide both name and email"}), 400
        
    # 3. Create a new Student object using our blueprint from two.py
    new_student = Student(name=data['name'], email=data['email'])
    
    # 4. Save it to the database
    db.session.add(new_student)
    db.session.commit()
    
    # 5. Send a success message back
    return jsonify({"message": "Student added successfully!", "student_id": new_student.id}), 201



@app.route('/books', methods=['POST'])
def add_book():
    # 1. Get the JSON data sent by the user
    data = request.get_json()
    
    # 2. Check if the user actually provided a name and email
    if not data or 'title' not in data or 'author' not in data:
        return jsonify({"error": "Please provide both title and author"}), 400
        
    # 3. Create a new Student object using our blueprint from two.py
    new_book = Book(title=data['title'], author=data['author'])
    
    # 4. Save it to the database
    db.session.add(new_book)
    db.session.commit()
    
    # 5. Send a success message back
    return jsonify({"message": "Book added successfully!", "book_id": new_book.id}), 201

@app.route('/borrow', methods=['POST'])
def borrow_book():
    data = request.get_json()
    
    # 1. Check if both IDs were sent
    if not data or 'student_id' not in data or 'book_id' not in data:
        return jsonify({"error": "Please provide student_id and book_id"}), 400
        
    # 2. Look for the student and the book in the database
    student = Student.query.get(data['student_id'])
    book = Book.query.get(data['book_id'])
    
    # 3. Validation checks
    if not student:
        return jsonify({"error": "Student not found"}), 404
    if not book:
        return jsonify({"error": "Book not found"}), 404
        
    # 4. Check if the book is already borrowed
    if not book.is_available:
        return jsonify({"error": "Sorry, this book is already borrowed."}), 400
        
    # 5. Update the book status (The Magic)
    book.is_available = False
    db.session.commit()
    
    return jsonify({
        "message": f"Success! {student.name} borrowed '{book.title}'.",
        "book_status": "Borrowed"
    }), 200
    
    
@app.route('/books', methods=['GET'])
def get_books():
    # Get all books from the database
    all_books = Book.query.all()
    
    output = []
    # Loop through the books and format them
    for book in all_books:
        book_data = {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "available": book.is_available
        }
        output.append(book_data)
        
    return jsonify(output), 200

@app.route('/return', methods=['POST'])
def return_book():
    data = request.get_json()
    
    if not data or 'book_id' not in data:
        return jsonify({"error": "Please provide book_id"}), 400
        
    book = Book.query.get(data['book_id'])
    
    if not book:
        return jsonify({"error": "Book not found"}), 404
        
    if book.is_available:
        return jsonify({"error": "This book is already in the library!"}), 400
        
    # The magic logic: flip it back to available
    book.is_available = True
    db.session.commit()
    
    return jsonify({"message": f"Success! '{book.title}' has been returned."}), 200

if __name__ == '__main__':
    app.run(debug=True)