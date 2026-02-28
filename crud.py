from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "publish_date": "2008-08-01"},
    {"id": 2, "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "publish_date": "1999-10-20"},
    {"id": 3, "title": "Design Patterns", "author": "Erich Gamma", "publish_date": "1994-10-31"},
    {"id": 4, "title": "Introduction to Algorithms", "author": "Thomas H. Cormen", "publish_date": "2009-07-31"},
]

app = FastAPI()

@app.get("/books")
def get_books():
    return books

@app.get("/books/{book_id}")
def get_book(book_id : int):
    for book in books:
        if book['id'] == book_id :
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

class Book(BaseModel):
    id: int
    title: str
    author: str
    publish_date: str

@app.post("/books")
def create_book(book: Book):
    new_book = book.model_dump()
    books.append(new_book)
    return new_book


class BookUpdate(BaseModel):
    title: str
    author: str
    publish_date: str

@app.put("/books/{book_id}")
def update_book(book_id: int, new_book : BookUpdate):
    for book in books:
        if book['id'] == book_id:
            book['title'] = new_book.title
            book['author'] = new_book.author
            book['publish_date'] = new_book.publish_date
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No book with id {book_id}")

@app.delete("/books/{book_id}")
def delete_book(book_id : int):
    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            return {"Message" : "Book Deleted"}
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No book with id {book_id}")
