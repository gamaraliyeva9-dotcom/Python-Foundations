import csv
import json

def load_data():
    with open("library_management/library_settings.json", "r") as file:
        settings = json.load(file)
    with open("library_management/books.csv", "r") as file:
        books = list(csv.DictReader(file))
    return settings, books

def save_books(books):
    with open("books.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["book_id", "title", "author", "available"])
        writer.writeheader()
        writer.writerows(books)

def display_books(books):
    for book in books:
        status = "Available" if book["available"] == "True" else "Borrowed"
        print(book["book_id"], book["title"], book["author"], status)

def search_book(books):
    name = input("Enter title or ID: ").strip().lower()
    for book in books:
        if book["title"].lower() == name or book["book_id"].lower() == name:
            print(book)
            return
    print("Book was not found")

def add_book(books):
    id = input("Book ID: ").strip()
    title = input("Title: ").strip()
    author = input("Author: ").strip()

    if not id or not title or not author:
        print("Invalid input")
        return

    for book in books:
        if book["book_id"] == id:
            print("ID already exists")
            return

    book = {"book_id": id, "title": title, "author": author, "available": "True"}
    books.append(book)
    with open("books.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=book.keys())
        writer.writerow(book)
    print("Book is aadded")

def change_status(books, available):
    id = input("Book ID: ")
    for book in books:
        if book["book_id"] == id:
            if book["available"] == available:
                print("Book already has this status")
            else:
                book["available"] = available
                save_books(books)
                print("Book status updated")
            return
    print("Book not found")

def library_report(settings, books):
    available = 0
    for book in books:
        if book["available"] == "True":
            available += 1

    report = {
        "library_name": settings["library_name"],
        "total_books": len(books),
        "available_books": available,
        "borrowed_books": len(books) - available
    }
    with open("library_report.json", "w") as file:
        json.dump(report, file, indent=4)
    print("Report saved")

def main():
    try:
        settings, books = load_data()

        while True:
            print("1. Display all books")
            print("2. Search for a book")
            print("3. Add a new book")
            print("4. Borrow a book")
            print("5. Return a book")
            print("6. Generate library report")
            print("7. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                display_books(books)
            elif choice == "2":
                search_book(books)
            elif choice == "3":
                add_book(books)
            elif choice == "4":
                change_status(books, "False")
            elif choice == "5":
                change_status(books, "True")
            elif choice == "6":
                library_report(settings, books)
            elif choice == "7":
                break
            else:
                print("Invalid choice")

    except FileNotFoundError:
        print("File is not found")
    except json.JSONDecodeError:
        print("Invalid JSON")
    except ValueError:
        print("Invalid data")
    except KeyError:
        print("Missing data key")

main()
