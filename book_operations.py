from database import get_db

db = get_db()
books = db["books"]

def add_book():
    title = input("Title: ")
    author = input("Author: ")
    genre = input("Genre: ")
    year = int(input("Year: "))
    available = input("Available (yes/no)? ").lower() == 'yes'
    books.insert_one({
        "title" : title,
        "author" : author,
        "genre" : genre,
        "year" : year,
        "avialable" : available
    })
    print("Book Added!!")

def view_books():
    for book in books.find():
        print(book)

#find_one is used because we are searching for a specific book fro books documents
def search_book():
    title = input("Enter the title to search: ")
    res = books.find_one({"title" : {"$regex": title, "$options" : "i"}})
    print(res if res else "Book not found.")

def update_book():
    title = input("Enter the title to update: ")
    book = books.find_one({"title" : title})
    if book:
        author = input(f"New author (current: {book['author']}): ") or book['author']
        books.update_one({"title" : title}, {"$set": {"author" : author}})
        print("Book Updated!!")
    else:
        print("Book not Found!!!")

def delete_book():
    title = input("Enter the title: ")
    res = books.delete_one({"title" : title})
    print("Deleted!!" if res.deleted_count else "Book not found!!")
    