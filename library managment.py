class library:

    def __init__(self,list_of_books, name):
        self.booklist = list_of_books
        self.name = name
        self.lenddict = {}
    
    def displaybooks(self):
        print(f"We have the following books in my library: {self.name}")
        for book in self.booklist:
            print(book)

    def lendbook(self,user, book):
        if book not in self.booklist:
            print("sorry, we do not have that book.")
        elif book in self.lenddict:
            print(f"The book is already being used by {self.lenddict[book]}")
        else:
            self.lenddict[book] = user
            print("Lender book database has been updated. You can take the book now.")

    def addbook(self, book):
        self.booklist.append(book)
        print(f"{book} has been added to the book list.")

    def returnbook(self, book):
        if book in self.lenddict:
            del self.lenddict[book]
            print("that book wasnt borrowed from over the cup of teas library book selection.")

if __name__ == '__main__':
    books = library(['Python', 'rich dad poor dad', 'harry potter', 'c++ basics', ' algorithmby clrs'], "lets upskill" )
    user_name = input("Welcome to my library! please enter your name: ")
    
    while True:
        print(f"\n Hello  {user_name}, welcome to the {books.name} library. Please choose an option")
        print("1. Display books\n2. Lend a book\n3. Add a book\n4. Return a book\n5. Quit")
        user_choice = input("Enter your choice to continue")
        if user_choice not in ['1', '2', '3', '4', '5']:
            print("Please enter a valid option")
            continue

        if user_choice == '1':
            books.displaybooks()
        elif user_choice == '2':
            book = input("Enter the name of the book you want to lend: ")
            books.lendbook(user_name, book)
        elif user_choice == '3':
            book = input("Enter the name of the book you want to add: ")
            books.addbook(book)
        elif user_choice == '4':
            book = input("Enter the name of the book you want to return: ")
            books.returnbook(book)
        elif user_choice == '5':
            print(f"Thank you for using over a cup of tea library, {user_name}. Goodbye! ")
            break
