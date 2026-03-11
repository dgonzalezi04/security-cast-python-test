import pytest

from app.book_manager import BookManager

@pytest.fixture
def book_manager():
    manager = BookManager("sqlite:///:memory:")
    yield manager
    manager.close()

def test_add_book(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)

    books = book_manager.get_all_books()

    assert len(books) == 1
    assert books[0].title == "1984"
    assert books[0].author == "George Orwell"
    assert books[0].year == 1949

def test_get_all_books(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)
    book_manager.add_book("Dune", "Frank Herbert", 1965)

    books = book_manager.get_all_books()

    assert len(books) == 2
    assert books[0].title == "1984"
    assert books[1].title == "Dune"

def test_find_book_by_title(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)

    result = book_manager.find_book("1984")

    assert len(result) == 1
    assert result[0].author == "George Orwell"

def test_find_book_by_author(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)

    result = book_manager.find_book("George Orwell")

    assert len(result) == 1
    assert result[0].title == "1984"

def test_find_book_partial_match(book_manager):
    book_manager.add_book(
        "Harry Potter and the Philosopher's Stone", "J.K. Rowling", 1997
    )

    result = book_manager.find_book("Harry")

    assert len(result) == 1
    assert "Harry Potter" in result[0].title

def test_delete_book(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)

    books = book_manager.get_all_books()
    assert len(books) == 1

    book_manager.delete_book(books[0].id)

    books = book_manager.get_all_books()
    assert len(books) == 0

def test_delete_non_existent_book(book_manager):
    with pytest.raises(ValueError, match="does not exist"):
        book_manager.delete_book(999)

def test_add_book_with_empty_title(book_manager):
    with pytest.raises(ValueError, match="Title cannot be empty"):
        book_manager.add_book("", "George Orwell", 1949)

def test_add_book_with_empty_author(book_manager):
    with pytest.raises(ValueError, match="Author cannot be empty"):
        book_manager.add_book("1984", "", 1949)

def test_add_book_with_invalid_year(book_manager):
    with pytest.raises(ValueError, match="Year must be between 0 and 3000"):
        book_manager.add_book("1984", "George Orwell", 5000)

def test_find_book_with_empty_query_returns_empty_list(book_manager):
    book_manager.add_book("1984", "George Orwell", 1949)

    result = book_manager.find_book("   ")

    assert result == []
