class Book:
    def __init__(self):
        self.title = ""
        self.author = ""
        self.year = 0
        self.available = True

    def get_book_info(self):
        print("\n------ADD A NEW BOOK TO THE LIBRARY------")
        self.title = input("Book title: ").strip()
        self.author = input("Author name: ").strip()

        while True:
            try:
                self.year = int(input("Publication year: "))
                if self.year > 0:
                    break
                else:
                    print("Year should be a positive number, try again.")
            except:
                print("Please enter a valid year (numbers only).")

    def borrow_book(self):
        if self.available:
            self.available = False
            print(f"\nYou borrowed '{self.title}' by {self.author}. Enjoy reading!")
        else:
            print(f"\nSorry, '{self.title}' is already borrowed by someone else.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"\nThanks for returning '{self.title}'!")
        else:
            print(f"\n'{self.title}' was not borrowed, so nothing to return.")

    def display_info(self):
        print("\n------BOOK INFORMATION------")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")

        if self.available:
            print("Status: Available")
        else:
            print("Status: Borrowed")

        print("______________________")


# Main part
print("Welcome to the Library!")

book = Book()
book.get_book_info()

while True:
    print("\nWhat do you want to do?")
    print("1 - Borrow the book")
    print("2 - Return the book")
    print("3 - Show book info")
    print("4 - Exit")

    choice = input("Enter number (1-4): ").strip()

    if choice == "1":
        book.borrow_book()
    elif choice == "2":
        book.return_book()
    elif choice == "3":
        book.display_info()
    elif choice == "4":
        print("\nTHANKS FOR USING THE LIBRARY!")
        break
    else:
        print("Invalid choice, please pick 1, 2, 3 or 4.")
