from library import Library, AddBook, RemoveBook, DisplayBooks, SearchBook, IssueBook, ReturnBook


def prompt_continue():
    choice = input(
        "Press Enter to go back to menu or type 'exit' to quit: ").strip().lower()
    if choice == 'exit':
        print("Exiting the program.")
        return False
    return True

# Path to your library JSON file

def main():
    lib = Library(
        list_of_books_path=r"Desktop\GithubProjects\Web Development\Project\Library managemnt system\list.json",
        name_of_library="My Personal Library"
    )

    operations = {
        '1': AddBook(lib),
        '2': RemoveBook(lib),
        '3': DisplayBooks(lib),
        '4': SearchBook(lib),
        '5': IssueBook(lib),
        '6': ReturnBook(lib),
    }

    while True:
        print("\n***Library Menu***")
        print("1. Add book")
        print("2. Remove book")
        print("3. Display books")
        print("4. Search book")
        print("5. Issue book")
        print("6. Return book")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == '7':
            print("Exiting the program.")
            break

        operation = operations.get(choice)
        if operation:
            operation.execute()
            if not prompt_continue():
                break
        else:
            print("Invalid choice. Please select a number from 1 to 7.")


if __name__ == "__main__":
    main()
