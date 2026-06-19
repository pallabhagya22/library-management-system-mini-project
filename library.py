library = []
while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Delete Book")
    print("6. Exit")
    choice = input("Enter your choice: ")
    # Add Book
    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        book = {
            "id": book_id,
            "title": title,
            "author": author,
            "issued": False
        }
        library.append(book)
        print("Book added successfully!")
    # View Books
    elif choice == "2":
        if not library:
            print("No books available.")
        else:
            print("\n--- Book List ---")
            for book in library:
                status = "Issued" if book["issued"] else "Available"
                print(f"ID: {book['id']}, Title: {book['title']}, Author: {book['author']}, Status: {status}")
    # Issue Book
    elif choice == "3":
        book_id = input("Enter Book ID to issue: ")
        found = False
        for book in library:
            if book["id"] == book_id:
                found = True
                if not book["issued"]:
                    book["issued"] = True
                    print("Book issued successfully!")
                else:
                    print("Book is already issued!")
                break
        if not found:
            print("Book not found!")
    # Return Book
    elif choice == "4":
        book_id = input("Enter Book ID to return: ")
        found = False
        for book in library:
            if book["id"] == book_id:
                found = True
                if book["issued"]:
                    book["issued"] = False
                    print("Book returned successfully!")
                else:
                    print("This book was not issued!")
                break
        if not found:
            print("Book not found!")
    # Delete Book
    elif choice == "5":
        book_id = input("Enter Book ID to delete: ")
        found = False

        for book in library:
            if book["id"] == book_id:
                library.remove(book)
                found = True
                print("Book deleted successfully!")
                break

        if not found:
            print("Book not found!")
    # Exit
    elif choice == "6":
        print("Thank You! Exiting Library Management System...")
        break

    else:
        print("Invalid choice! Please try again.")