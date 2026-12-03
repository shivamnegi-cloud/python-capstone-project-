import csv
import os

FILE_NAME = "books.csv"
FIELDS = ["book_id", "title", "author", "category", "status", "issued_to"]


def load_books():
    """Read all book records from the CSV file."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_books(books):
    """Save the updated book records to the CSV file."""
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(books)


def display_books(books):
    if not books:
        print("\\nNo book records found.")
        return

    print("\\n" + "-" * 105)
    print("{:<8} {:<32} {:<23} {:<17} {:<12} {}".format(
        "ID", "TITLE", "AUTHOR", "CATEGORY", "STATUS", "ISSUED TO"))
    print("-" * 105)
    for book in books:
        print("{:<8} {:<32} {:<23} {:<17} {:<12} {}".format(
            book["book_id"], book["title"][:31], book["author"][:22],
            book["category"][:16], book["status"], book["issued_to"]))
    print("-" * 105)


def add_book(books):
    book_id = input("Enter book ID: ").strip().upper()
    if any(book["book_id"].lower() == book_id.lower() for book in books):
        print("This book ID already exists.")
        return

    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    category = input("Enter category: ").strip()

    if not all([book_id, title, author, category]):
        print("All fields are required.")
        return

    books.append({
        "book_id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "status": "Available",
        "issued_to": ""
    })
    save_books(books)
    print("Book added successfully.")


def search_book(books):
    term = input("Enter book ID or title to search: ").strip().lower()
    results = [
        book for book in books
        if term in book["book_id"].lower()
        or term in book["title"].lower()
    ]
    display_books(results)


def issue_book(books):
    book_id = input("Enter book ID to issue: ").strip().upper()
    for book in books:
        if book["book_id"].upper() == book_id:
            if book["status"] == "Issued":
                print("This book is already issued.")
                return
            student = input("Enter student name: ").strip()
            if not student:
                print("Student name cannot be empty.")
                return
            book["status"] = "Issued"
            book["issued_to"] = student
            save_books(books)
            print("Book issued successfully to", student)
            return
    print("Book ID not found.")


def return_book(books):
    book_id = input("Enter book ID to return: ").strip().upper()
    for book in books:
        if book["book_id"].upper() == book_id:
            if book["status"] == "Available":
                print("This book is already available.")
                return
            book["status"] = "Available"
            book["issued_to"] = ""
            save_books(books)
            print("Book returned successfully.")
            return
    print("Book ID not found.")


def delete_book(books):
    book_id = input("Enter book ID to delete: ").strip().upper()
    for book in books:
        if book["book_id"].upper() == book_id:
            if book["status"] == "Issued":
                print("Return this book before deleting its record.")
                return
            books.remove(book)
            save_books(books)
            print("Book record deleted.")
            return
    print("Book ID not found.")


def show_summary(books):
    total = len(books)
    issued = sum(1 for book in books if book["status"] == "Issued")
    available = total - issued
    print("\\nLIBRARY SUMMARY")
    print("Total books     :", total)
    print("Available books :", available)
    print("Issued books    :", issued)


def main():
    books = load_books()

    while True:
        print("\\n========== LIBRARY MANAGEMENT SYSTEM ==========")
        print("1. Display all books")
        print("2. Add a new book")
        print("3. Search for a book")
        print("4. Issue a book")
        print("5. Return a book")
        print("6. Delete a book record")
        print("7. Library summary")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            display_books(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            search_book(books)
        elif choice == "4":
            issue_book(books)
        elif choice == "5":
            return_book(books)
        elif choice == "6":
            delete_book(books)
        elif choice == "7":
            show_summary(books)
        elif choice == "8":
            print("Thank you for using the Library Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
