from typing import List

from fastapi import FastAPI, HTTPException, Query

from app.book_manager import BookManager
from app.schemas import BookCreate, BookResponse

app = FastAPI(
    title="Book Catalog API",
    description="API para gestionar un catálogo de libros",
    version="1.0.0",
)

manager = BookManager(db_url="sqlite:///books.db")

@app.get("/")
def read_root():
    return {"message": "Book Catalog API is running"}

@app.post("/books", response_model=BookResponse, status_code=201)
def create_book(book: BookCreate):
    try:
        created = manager.add_book(book.title, book.author, book.year)
        return created
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

@app.get("/books", response_model=List[BookResponse])
def list_books():
    return manager.get_all_books()

@app.get("/books/search", response_model=List[BookResponse])
def search_books(q: str = Query(..., min_length=1)):
    try:
        return manager.find_book(q)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    try:
        manager.delete_book(book_id)
        return {"message": f"Book with id {book_id} was deleted successfully"}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
