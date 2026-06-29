from fastapi import FastAPI, HTTPException

app = FastAPI()

books = [
  {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  },
  {
    "id": 2,
    "title": "MySQL Basic",
    "author": "Nguyen Van B",
    "category": "gamming",
    "year": 2023,
    "is_available": False
  },
  {
    "id": 3,
    "title": "MySQL Basic",
    "author": "Nguyen Van B",
    "category": "pro",
    "year": 2023,
    "is_available": False
  },
  {
    "id": 4,
    "title": "MySQL Basic",
    "author": "Nguyen Van B",
    "category": "pro",
    "year": 2024,
    "is_available": False
  }
]

@app.get('/books/statistics')
def get_books_statistics():
    available_books = 0
    borrowed_books = 0
    for book in books:
        if book.get("is_available") == True:
            available_books += 1
        else:
            borrowed_books += 1
    return {
"total_books": len(books),
"available_books": available_books,
"borrowed_books": borrowed_books
}

@app.get('/books/categories')
def get_books_categorties():
    list_categorties = list()
    for book in books:
        list_categorties.append(book['category'])
    list_categorties = list(set(list_categorties))
    return list_categorties

@app.get('/books/latest')
def get_books_latest():
    if books == []:
        return {"message": "No books available"}
    book_max = max(book.get('year') for book in books)
    for book in books:
        if book.get('year') == book_max:
            return book