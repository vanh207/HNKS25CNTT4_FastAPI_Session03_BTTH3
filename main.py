from fastapi import FastAPI
app = FastAPI()
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": True
    }
]
@app.get("/books/statistics")
def book_statistics():
    available_books = 0
    borrowed_books = 0
    for value in books:
        if value["is_available"]:
            available_books+=1
        else:
            borrowed_books+=1
    return {
    "total_books": len(books),
    "available_books": available_books,
    "borrowed_books": borrowed_books
    }
@app.get("/books/categories")
def books_categories():
    categories = []
    for value in books:
        if value["category"] not in categories:
            categories.append(value["category"])
    return {
  "categories": f"categories:{categories}"
}

@app.get("/books/latest")
def books_latest():
    if not books:
        return {
  "message": "No books available"
}
    max_year = max(books, key=lambda books:books["year"])
    return max_year