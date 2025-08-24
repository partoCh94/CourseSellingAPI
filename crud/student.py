from database import db
from bson.objectid import ObjectId

collection = db["student"]

def create_student(data: dict):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def get_all_students():
    return list(collection.find())

def get_student_by_id(student_id: str):
    return collection.find_one({"_id": ObjectId(student_id)})

def update_student(student_id: str, data: dict):
    collection.update_one({"_id": ObjectId(student_id)}, {"$set": data})
    return get_student_by_id(student_id)

def delete_student(student_id: str):
    collection.delete_one({"_id": ObjectId(student_id)})
