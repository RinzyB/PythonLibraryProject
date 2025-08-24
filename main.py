from src.Library import Library
import mysql.connector

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name} !')  # Press Ctrl+F8 to toggle the breakpoint.


def libPortal():
    user = input("Welcome to the Library Portal. Please enter username: ")
    print(f"Hello {user}! ")
    while (True):
        opts = "1. Display all Books \n 2. Lend a Book \n 3. Add a Book \n 4. Return a Book \n Q: to Quit \n"
        inp = input(f"\nPlease select an option from the below - \n {opts}")
        if inp.upper() == 'Q':
            lib.closeDB()
            print(f"Thank you for using the Library Portal {user} !")
            break
        elif inp == '1':
            lib.displayBooks()
        elif inp == '2':
            book = input("Enter the name of the book you want to borrow: ")
            lib.lendBook(book, user)
        elif inp == '3':
            newbook = input("Enter the name of the book you want to Add to the library: ")
            lib.addBook(newbook)
        elif inp == '4':
            retbook = input("Enter the name of the book you want to Return: ")
            lib.returnBook(retbook)
        else:
            print("Error: Please enter a valid option!")


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    lib = Library()
    libPortal()
