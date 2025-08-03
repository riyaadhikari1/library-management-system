import json
import os

# Main class for all operations


class Library:
    """
    This class keeps track of books in a library.
    It allows adding, removing, displaying, searching, issuing, and returning books.
    """

    def __init__(self, list_of_books_path, name_of_library):
        self.list_of_books_path = list_of_books_path
        self.name_of_library = name_of_library
        self.books_list = []

        if os.path.exists(self.list_of_books_path):
            with open(self.list_of_books_path, 'r', encoding='utf-8') as bk:
                try:
                    self.books_list = json.load(bk)
                except json.JSONDecodeError:
                    print(
                        f"Error: The file {self.list_of_books_path} contains invalid JSON.")
                    self.books_list = []
        else:
            print(
                f"Warning: {self.list_of_books_path} does not exist. Starting with an empty library.")
            self.books_list = []
        print("Number of books loaded:", len(self.books_list))

    def add_book(self, book_data):
        if any(book["title"] == book_data["title"] for book in self.books_list):
            return False  
        self.books_list.append(book_data)
        self.save_books()
        return True

    def remove_book(self, title):
        for book in self.books_list:
            if book["title"] == title:
                self.books_list.remove(book)
                self.save_books()
                return True
        return False

    def display_books(self):
        if not self.books_list:
            return False
        return self.books_list

    def search_book(self, title):
        for book in self.books_list:
            if book["title"] == title:
                return book
        return None

    def issue_book(self, title):
        for book in self.books_list:
            if book["title"] == title:
                if book.get("issued", False):
                    return "already_issued"
                book["issued"] = True
                self.save_books()
                return "issued"
        return "not_found"

    def return_book(self, book_data):
        for book in self.books_list:
            if book["title"] == book_data["title"]:
                if not book.get("issued", False):
                    return "not_issued"
                book.pop("issued", None)  # Remove issued status on return
                self.save_books()
                return "returned"
        return "not_found"

    def save_books(self):
        with open(self.list_of_books_path, 'w', encoding='utf-8') as bk:
            json.dump(self.books_list, bk, indent=4)


# Base class for all operations
class LibraryOperation:
    def __init__(self, library):
        self.library = library

    def execute(self):
        pass


class AddBook(LibraryOperation):
    def execute(self):
        try:
            book = {
                "title": input("Enter book title: "),
                "author": input("Enter book author: "),
                "year": int(input("Enter publication year: ")),
                "country": input("Enter country: "),
                "language": input("Enter language: ")
            }
            added = self.library.add_book(book)
            if added:
                print(f"Book '{book['title']}' added to the library.")
            else:
                print(f"Book '{book['title']}' already exists in the library.")
        except ValueError:
            print("Invalid input. Please enter correct data types.")


class RemoveBook(LibraryOperation):
    def execute(self):
        title = input("Enter book title to remove: ")
        removed = self.library.remove_book(title)
        if removed:
            print(f"Book '{title}' removed from the library.")
        else:
            print(f"Book '{title}' not found in the library.")


class DisplayBooks(LibraryOperation):
    def execute(self):
        books = self.library.display_books()
        if not books:
            print("No books available in the library.")
            return
        print("Books available in the library:")
        for book in books:
            print(json.dumps(book, indent=4))
            print(
                f"Status: {'Issued' if book.get('issued', False) else 'Available'}\n")


class SearchBook(LibraryOperation):
    def execute(self):
        title = input("Enter book title to search: ")
        book = self.library.search_book(title)
        if book:
            print("Book found:")
            print(json.dumps(book, indent=4))
        else:
            print(f"Book '{title}' not found.")


class IssueBook(LibraryOperation):
    def execute(self):
        title = input("Enter book title to issue: ")
        result = self.library.issue_book(title)
        if result == "issued":
            print(f"Book '{title}' has been issued.")
        elif result == "already_issued":
            print(f"Book '{title}' is already issued.")
        else:
            print(f"Book '{title}' is not available for issue.")


class ReturnBook(LibraryOperation):
    def execute(self):
        try:
            book = {
                "title": input("Enter book title: "),
                "author": input("Enter book author: "),
                "year": int(input("Enter publication year: ")),
                "country": input("Enter country: "),
                "language": input("Enter language: ")
            }
            result = self.library.return_book(book)
            if result == "returned":
                print(f"Book '{book['title']}' returned to the library.")
            elif result == "not_issued":
                print(f"Book '{book['title']}' is not currently issued.")
            else:
                print(f"Book '{book['title']}' not found in the library.")
        except ValueError:
            print("Invalid input. Please enter correct data types.")
