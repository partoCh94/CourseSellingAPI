from database import db
from bson.objectid import ObjectId

collection = db["instructor"]

def create_instructor(data: dict):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def get_all_instructors():
    return list(collection.find())

def get_instructor_by_id(instructor_id: str):
    return collection.find_one({"_id": ObjectId(instructor_id)})

def update_instructor(instructor_id: str, data: dict):
    collection.update_one({"_id": ObjectId(instructor_id)}, {"$set": data})
    return get_instructor_by_id(instructor_id)

def delete_instructor(instructor_id: str):
    collection.delete_one({"_id": ObjectId(instructor_id)})
