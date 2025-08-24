from fastapi import APIRouter, HTTPException
from models.enrollment import Enrollment
from crud import enrollment as crud_enrollment

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/", response_model=dict)
async def create_enrollment(enrollment: Enrollment):
    return await crud.create_enrollment(enrollment.dict())

@router.get("/", response_model=list[dict])
async def get_enrollments():
    return await crud.get_enrollments()

@router.get("/{id}", response_model=dict)
async def get_enrollment(id: str):
    enrollment = await crud.get_enrollment(id)
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enrollment

@router.delete("/{id}")
async def delete_enrollment(id: str):
    success = await crud.delete_enrollment(id)
    if not success:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Enrollment deleted"}

@router.get("/student/{student_id}", response_model=list[dict])
async def get_student_courses(student_id: str):
    return await crud.get_student_courses(student_id)

@router.get("/course/{course_id}", response_model=list[dict])
async def get_course_students(course_id: str):
    return await crud.get_course_students(course_id)