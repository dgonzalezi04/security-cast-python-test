from typing import List, Optional

from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError

from app.database import Base, get_engine, get_session_factory
from app.models import Book

class BookManager:
    def __init__(self, db_url: str = "sqlite:///books.db"):
        self.engine = get_engine(db_url)
        Base.metadata.create_all(self.engine)
        SessionLocal = get_session_factory(self.engine)
        self.session = SessionLocal()

    def add_book(self, title: str, author: str, year: int) -> Book:
        """
        Agrega un libro al catálogo.
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        if not author or not author.strip():
            raise ValueError("Author cannot be empty")

        if not isinstance(year, int):
            raise ValueError("Year must be an integer")

        if year < 0 or year > 3000:
            raise ValueError("Year must be between 0 and 3000")

        new_book = Book(title=title.strip(), author=author.strip(), year=year,)

        try:
            self.session.add(new_book)
            self.session.commit()
            self.session.refresh(new_book)
            return new_book
        except SQLAlchemyError as exc:
            self.session.rollback()
            raise RuntimeError(f"Database error while adding book: {exc}") from exc

    def get_all_books(self) -> List[Book]:
        """
        Devuelve todos los libros del catálogo.
        """
        return self.session.query(Book).order_by(Book.id.asc()).all()

    def find_book(self, query: str) -> List[Book]:
        """
        Busca libros por título o autor.
        """
        if query is None:
            raise ValueError("Query cannot be None")

        query = query.strip()
        if not query:
            return []

        return (
            self.session.query(Book)
            .filter(
                or_(Book.title.ilike(f"%{query}%"), Book.author.ilike(f"%{query}%"),)
            )
            .order_by(Book.id.asc())
            .all()
        )

    def delete_book(self, book_id: int) -> None:
        """
        Elimina un libro por ID.
        """
        if not isinstance(book_id, int):
            raise ValueError("book_id must be an integer")

        book: Optional[Book] = self.session.get(Book, book_id)

        if not book:
            raise ValueError(f"Book with id {book_id} does not exist")

        try:
            self.session.delete(book)
            self.session.commit()
        except SQLAlchemyError as exc:
            self.session.rollback()
            raise RuntimeError(f"Database error while deleting book: {exc}") from exc

    def close(self) -> None:
        """
        Cierra la sesión.
        """
        self.session.close()
