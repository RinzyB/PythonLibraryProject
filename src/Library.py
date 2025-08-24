# Library class functions
import mysql.connector
import configparser

class Library:
    def __init__(self):
        self.lendDict = {}
        self.booksList = []
        # Create a ConfigParser object
        self.config = configparser.ConfigParser()
        self.config.read("./config.ini")
        self.dbconfig = self.config['database']
        self.db = mysql.connector.connect(host=self.dbconfig['host'],
                                          user=self.config['database']['user'],
                                          passwd=self.config['database']['pwd'],
                                          database=self.config['database']['db'])
        self.cur = self.db.cursor()

    def loadBookList(self):
        self.lendDict = {}
        self.booksList = []
        self.cur.execute("select bookname, lentTo from librarybooks")
        res = self.cur.fetchall()
        for row in res:
            self.booksList.append(row[0])
            if row[1] is not None:
                self.lendDict.update({row[0]: row[1]})

    def closeDB(self):
        self.cur.close()
        self.db.close()

    def displayBooks(self):
        print("Following books are available in the Library: ")
        self.loadBookList()
        for book in self.booksList:
            print(book)

    def lendBook(self, book, user):
        self.loadBookList()
        if book in self.booksList:
            if book not in self.lendDict.keys():
                self.cur.execute(f"update librarybooks set lentTo = '{user}' where bookname = '{book}'")
                self.db.commit()
                print(f"Book {book} lent to user: {user}")
            else:
                print(f"Sorry this book {book} is currently lent by: {self.lendDict[book]} !")
        else:
            print(f"Apologies, this book {book} is not available in the Library.")

    def addBook(self, book):
        if book in self.booksList:
            print(f"Error: Book {book} already exists")
        else:
            sql = "insert into librarybooks values(%s, %s)"
            vals = (book, None)
            self.cur.execute(sql, vals)
            self.db.commit()
            print(f"Book {book} added to the library list")

    def returnBook(self,book):
        self.loadBookList()
        if book in self.lendDict.keys():
            sql = "update librarybooks set lentTo = %s where bookname = %s"
            vals = (None, book)
            self.cur.execute(sql, vals)
            self.db.commit()
            print(f"Book {book} successfully returned!")
        else:
            print(f"Error: The book {book} does not exists in the Lending Dictionary!")
