from fastapi import APIRouter, HTTPException
from models.course import Course
from crud import course as crud_course

router = APIRouter(prefix="/courses", tags=["courses"])


def to_course_model(doc):
    return Course(id=str(doc["_id"]), name=doc["name"])

@router.post("/", response_model=dict)
def create_course_route(course: Course):
    _id = crud_course.create_course(course.dict())
    return {"id": _id}


@router.get("/", response_model=list)
def get_courses():
    courses = crud_course.get_all_courses()
    return [to_course_model(i) for i in courses]

@router.get("/{id}", response_model=Course)
def get_course(id: str):
    course_doc = crud_course.get_course_by_id(id)
    if not course_doc:
        raise HTTPException(status_code=404, detail="Course not found")
    return to_course_model(course_doc)

@router.put("/{id}", response_model=dict)
def update_instructor(id: str, course: Course):
    updated = crud_course.update_course(id, course.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Course not found")
    updated["_id"] = str(updated["_id"])
    return updated

@router.delete("/{id}")
def delete_instructor(id: str):
    crud_course.delete_course(id)
    return {"message": "Course deleted"}
