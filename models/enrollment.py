from pydantic import BaseModel, EmailStr
from models.student import Student
from models.course import Course

class Enrollment(BaseModel):
 
    Student_id: str | None = None
    Course_id: str | None = None
    