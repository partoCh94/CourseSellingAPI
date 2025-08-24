from pydantic import BaseModel, EmailStr

class Instructor(BaseModel):
    
    name: str
    email: EmailStr
