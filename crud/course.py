from database import db
from bson.objectid import ObjectId

collection = db["course"]

def create_course(data: dict):
    result = collection.insert_one(data)
    return str(result.inserted_id)

def get_all_courses():
    return list(collection.find())

def get_course_by_id(course_id: str):
    return collection.find_one({"_id": ObjectId(course_id)})

def update_course(course_id: str, data: dict):
    collection.update_one({"_id": ObjectId(course_id)}, {"$set": data})
    return get_course_by_id(course_id)

def delete_course(course_id: str):
    collection.delete_one({"_id": ObjectId(course_id)})