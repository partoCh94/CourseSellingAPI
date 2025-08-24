from fastapi import APIRouter, HTTPException
from models.instructor import Instructor
from crud import instructor as crud_instructor

router = APIRouter(prefix="/instructors", tags=["Instructors"])


def to_instructor_model(doc):
    return Instructor(id=str(doc["_id"]), name=doc["name"], email=doc["email"])

@router.post("/", response_model=dict)
def create_instructor_route(instructor: Instructor):
    _id = crud_instructor.create_instructor(instructor.dict())
    return {"id": _id}


@router.get("/", response_model=list)
def get_instructors():
    instructors = crud_instructor.get_all_instructors()
    return [to_instructor_model(i) for i in instructors]

@router.get("/{id}", response_model=Instructor)
def get_instructor(id: str):
    instructor_doc = crud_instructor.get_instructor_by_id(id)
    if not instructor_doc:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return to_instructor_model(instructor_doc)

@router.put("/{id}", response_model=dict)
def update_instructor(id: str, instructor: Instructor):
    updated = crud_instructor.update_instructor(id, instructor.dict())
    if not updated:
        raise HTTPException(status_code=404, detail="Instructor not found")
    updated["_id"] = str(updated["_id"])
    return updated

@router.delete("/{id}")
def delete_instructor(id: str):
    crud_instructor.delete_instructor(id)
    return {"message": "Instructor deleted"}
