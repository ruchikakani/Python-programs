class Book:
    def __init__(self, title, author, genre):
        self.title = title
        self.author = author
        self.genre = genre

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Genre:", self.genre)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully.")

    def remove_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                self.books.remove(book)
                print("Book removed successfully.")
                return
        print("Book not found.")

    def search_by_author(self, author):
        found = False
        for book in self.books:
            if book.author.lower() == author.lower():
                book.display()
                found = True

        if not found:
            print("No book found by this author.")

    def display_by_genre(self, genre):
        found = False
        for book in self.books:
            if book.genre.lower() == genre.lower():
                book.display()
                found = True

        if not found:
            print("No book found in this genre.")

    def save_catalog(self):
        with open("library.txt", "w") as file:
            for book in self.books:
                file.write(f"{book.title},{book.author},{book.genre}\n")

        print("Catalog saved to library.txt")


library = Library()

while True:
    print("\n1. Add Book")
    print("2. Remove Book")
    print("3. Search by Author")
    print("4. Display by Genre")
    print("5. Save Catalog")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author: ")
        genre = input("Enter genre: ")

        book = Book(title, author, genre)
        library.add_book(book)

    elif choice == "2":
        title = input("Enter title to remove: ")
        library.remove_book(title)

    elif choice == "3":
        author = input("Enter author name: ")
        library.search_by_author(author)

    elif choice == "4":
        genre = input("Enter genre: ")
        library.display_by_genre(genre)

    elif choice == "5":
        library.save_catalog()

    elif choice == "6":
        print("Program ended.")
        break

    else:
        print("Invalid choice.")