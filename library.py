"""
Library Management System

Task:
- Create functions to manage a library using dictionaries and lists.
- Each book is stored in a dictionary with fields: { "id": int, "title": str, "author": str, "available": bool }
- Users can borrow and return books.
- Support *args for searching books by multiple fields (title, author).
- Support **kwargs for adding optional book details like "year", "genre".


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Books as a Book class.
- Library as a Library class with borrow() and return() methods.
"""

library = []

def add_book(book):
    """Add a new book into the library with flexible details.
        return "Book {book_title} added successfully!"
    """

def search_books(search_param):
    """Search for books by multiple keywords (title, author).
    return books that match search description.
    """

def borrow_book(book_id):
    """Borrow a book if available (msg: You borrowed {book_title}).
        else-> msg: Book {book_title} not available
    """
library = []

def add_book(id, title, author, **kwargs):
    book = {"id": id, "title": title, "author": author, "available": True}
    book.update(kwargs)
    library.append(book)
    print(f"Book {title} added successfully!")

def search_books(*args):
    results = []
    for book in library:
        if any(arg.lower() in book["title"].lower() or arg.lower() in book["author"].lower() for arg in args):
            results.append(book)
    if results:
        for b in results:
            print(b)
    else:
        print("No books found")

def borrow_book(book_id):
    for book in library:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                print(f"You borrowed {book['title']}")
            else:
                print(f"Book {book['title']} not available")
            return
    print("Book not found")
add_book(1, "Python Basics", "John Doe", year=2020, genre="Programming")
add_book(2, "Data Science Guide", "Jane Smith")

search_books("python", "jane")

borrow_book(1)
borrow_book(1)
