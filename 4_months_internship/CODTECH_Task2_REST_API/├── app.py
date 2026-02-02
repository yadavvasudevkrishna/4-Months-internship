from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory database
books = []

# Home Route
@app.route('/')
def home():
    return "CODTECH Library Management System REST API"

# CREATE - Add a new book
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    book = {
        "id": len(books) + 1,
        "title": data.get("title"),
        "author": data.get("author"),
        "year": data.get("year")
    }
    books.append(book)
    return jsonify({
        "message": "Book added successfully",
        "book": book
    }), 201

# READ - Get all books
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# READ - Get book by ID
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"message": "Book not found"}), 404

# UPDATE - Update book details
@app.route('/books/<int:book_id>', methods=['PUT'])
def update_book(book_id):
    data = request.get_json()
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title")
            book["author"] = data.get("author")
            book["year"] = data.get("year")
            return jsonify({
                "message": "Book updated successfully",
                "book": book
            })
    return jsonify({"message": "Book not found"}), 404

# DELETE - Delete a book
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return jsonify({"message": "Book deleted successfully"})
    return jsonify({"message": "Book not found"}), 404

# Run server
if __name__ == '__main__':
    app.run(debug=True)
