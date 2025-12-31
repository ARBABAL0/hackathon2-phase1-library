# library.py

library = []

def add_book(title, author):
    book = {
        "title": title,
        "author": author
    }
    library.append(book)

def view_books():
    return library

def search_book(title):
    for book in library:
        if book["title"].lower() == title.lower():
            return book
    return None

def delete_book(title):
    for book in library:
        if book["title"].lower() == title.lower():
            library.remove(book)
            return True
    return False
