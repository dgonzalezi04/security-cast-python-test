from sqlalchemy import Column, Integer, String

from app.database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    author = Column(String, nullable=False, index=True)
    year = Column(Integer, nullable=False)

    def __repr__(self) -> str:
        return f"Book(id={self.id}, title='{self.title}', author='{self.author}', year={self.year})"
