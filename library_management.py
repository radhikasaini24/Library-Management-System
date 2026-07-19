books = []

def add_book():
    title = input("Book Title: ")
    author = input("Author: ")

    books.append({
        "title": title,
        "author": author,
        "issued": False
    })

    print("Book Added Successfully!")

def view_books():
    if not books:
        print("No Books Available")
        return

    print("\nLibrary Books")
    for i, book in enumerate(books, 1):
        status = "Issued" if book["issued"] else "Available"
        print(f"{i}. {book['title']} | {book['author']} | {status}")

def search_book():
    name = input("Enter Book Name: ").lower()

    for book in books:
        if book["title"].lower() == name:
            print("Book Found")
            print(book)
            return

    print("Book Not Found")

def issue_book():
    name = input("Book Name: ").lower()

    for book in books:
        if book["title"].lower() == name:
            if not book["issued"]:
                book["issued"] = True
                print("Book Issued Successfully")
            else:
                print("Book Already Issued")
            return

    print("Book Not Found")

def return_book():
    name = input("Book Name: ").lower()

    for book in books:
        if book["title"].lower() == name:
            if book["issued"]:
                book["issued"] = False
                print("Book Returned Successfully")
            else:
                print("Book Was Not Issued")
            return

    print("Book Not Found")

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        issue_book()
    elif choice == "5":
        return_book()
    elif choice == "6":
        print("Thank You")
        break
    else:
        print("Invalid Choice")