from pydantic import BaseModel, EmailStr
from models.instructor import Instructor

class Course(BaseModel):
   
    instructor_id : str | None = None
    name: str
    