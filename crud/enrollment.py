from bson import ObjectId
from database import db

collection = db["enrollments"]  # نام کالکشن یکسان با course

# --------------------------
# Create
# --------------------------
async def create_enrollment(data: dict):
    data["student_id"] = ObjectId(data["student_id"])
    data["course_id"] = ObjectId(data["course_id"])
    result = await collection.insert_one(data)
    created = await collection.find_one({"_id": result.inserted_id})
    return {
        "id": str(created["_id"]),
        "student_id": str(created["student_id"]),
        "course_id": str(created["course_id"]),
    }

# --------------------------
# Read All
# --------------------------
async def get_all_enrollments():
    enrollments = []
    async for e in collection.find():
        enrollments.append({
            "id": str(e["_id"]),
            "student_id": str(e["student_id"]),
            "course_id": str(e["course_id"]),
        })
    return enrollments

# --------------------------
# Read One by ID
# --------------------------
async def get_enrollment_by_id(enrollment_id: str):
    e = await collection.find_one({"_id": ObjectId(enrollment_id)})
    if e:
        return {
            "id": str(e["_id"]),
            "student_id": str(e["student_id"]),
            "course_id": str(e["course_id"]),
        }

# --------------------------
# Delete
# --------------------------
async def delete_enrollment(enrollment_id: str):
    result = await collection.delete_one({"_id": ObjectId(enrollment_id)})
    return result.deleted_count > 0

# --------------------------
# Get all courses of a student
# --------------------------
async def get_student_courses(student_id: str):
    courses = []
    async for e in collection.find({"student_id": ObjectId(student_id)}):
        courses.append({
            "id": str(e["_id"]),
            "student_id": str(e["student_id"]),
            "course_id": str(e["course_id"]),
        })
    return courses

# --------------------------
# Get all students of a course
# --------------------------
async def get_course_students(course_id: str):
    students = []
    async for e in collection.find({"course_id": ObjectId(course_id)}):
        students.append({
            "id": str(e["_id"]),
            "student_id": str(e["student_id"]),
            "course_id": str(e["course_id"]),
        })
    return students