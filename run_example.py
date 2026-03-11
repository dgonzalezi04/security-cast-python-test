from app.book_manager import BookManager


def main():
    # Crear instancia del manager
    manager = BookManager("sqlite:///books.db")

    print("Adding books...")
    manager.add_book("1984", "George Orwell", 1949)
    manager.add_book("Dune", "Frank Herbert", 1965)

    print("\nAll books:")
    for book in manager.get_all_books():
        print(book)

    print("\nSearch results for 'George':")
    for book in manager.find_book("George"):
        print(book)

    print("\nDeleting first book...")
    books = manager.get_all_books()
    if books:
        manager.delete_book(books[0].id)

    print("\nRemaining books:")
    for book in manager.get_all_books():
        print(book)

    manager.close()


if __name__ == "__main__":
    main()
