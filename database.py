from pymongo import MongoClient
#MongoClient is a class

def get_db():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["library"]
    print(db)
    return db

