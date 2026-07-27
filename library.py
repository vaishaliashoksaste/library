import sqlite3

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    quantity INTEGER
)
""")

conn.commit()


# ---------------- FUNCTIONS ---------------- #

def add_book():
    title = input("Enter Book Name : ")
    author = input("Enter Author Name : ")
    quantity = int(input("Enter Quantity : "))

    cursor.execute(
        "INSERT INTO books(title,author,quantity) VALUES(?,?,?)",
        (title, author, quantity)
    )

    conn.commit()

    print("\nBook Added Successfully!\n")


def view_books():

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    print("\n========== BOOK LIST ==========")

    if len(books) == 0:
        print("No Books Found")

    else:
        for book in books:
            print(book)

    print()


def search_book():

    name = input("Enter Book Name : ")

    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ?",
        ('%' + name + '%',)
    )

    books = cursor.fetchall()

    if books:
        for book in books:
            print(book)
    else:
        print("Book Not Found")


def delete_book():

    book_id = int(input("Enter Book ID : "))

    cursor.execute(
        "DELETE FROM books WHERE id=?",
        (book_id,)
    )

    conn.commit()

    print("Book Deleted Successfully")


def update_quantity():

    book_id = int(input("Enter Book ID : "))
    quantity = int(input("Enter New Quantity : "))

    cursor.execute(
        "UPDATE books SET quantity=? WHERE id=?",
        (quantity, book_id)
    )

    conn.commit()

    print("Quantity Updated Successfully")


# ---------------- MENU ---------------- #

while True:

    print("========== LIBRARY MANAGEMENT ==========")

    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Quantity")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        update_quantity()

    elif choice == "5":
        delete_book()

    elif choice == "6":
        break

    else:
        print("Invalid Choice")

conn.close()