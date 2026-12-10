"""
Optional MongoDB CRUD demonstration.
Install pymongo and start MongoDB locally, or provide MONGODB_URI.
This is not required to run the main LibraSys website.
"""
import os
from pymongo import MongoClient


def demo():
    uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    client = MongoClient(uri, serverSelectionTimeoutMS=3000)
    db = client["librasys_demo"]
    collection = db["members"]

    # Create
    collection.insert_one({"name": "Demo Member", "email": "demo@example.com"})
    # Read
    print("Members:", list(collection.find({}, {"_id": 0})))
    # Update
    collection.update_one({"email": "demo@example.com"},
                          {"$set": {"name": "Updated Demo Member"}})
    # Delete
    collection.delete_one({"email": "demo@example.com"})
    print("MongoDB CRUD demonstration completed.")
    client.close()


if __name__ == "__main__":
    demo()
