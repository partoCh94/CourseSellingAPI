from fastapi import APIRouter, HTTPException
from models.student import Student
from crud import student as crud_student

router = APIRouter(prefix="/students", tags=["Students"])


def to_student_model(doc):
    return Student(id=str(doc["_id"]), name=doc["name"], email=doc["email"])

@router.post("/", response_model=dict)
def create_student_route(student: Student):
    _id = crud_student.create_student(student.dict())
    return {"id": _id}


@router.get("/", response_model=list)
def get_student():
    students = crud_student.get_all_students()
    return [to_student_model(i) for i in students]

@router.get("/{id}", response_model=Student)
def get_student(id: str):
    student_doc = crud_student.get_student_by_id(id)
    if not student_doc:
        raise HTTPException(status_code=404, detail="student not found")
    return to_student_model(student_doc)

@router.put("/{id}", response_model=dict)
def update_student(id: str, student: Student):
    updated = crud_student.update_student(id, student.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    updated["_id"] = str(updated["_id"])
    return updated

@router.delete("/{id}")
def delete_student(id: str):
    crud_student.delete_student(id)
    return {"message": "Student deleted"}
