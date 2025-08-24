from fastapi import FastAPI
from routers import instructor
from routers import course
from routers import enrollment
from routers import student
app = FastAPI(title="Course Selling API")

app.include_router(instructor.router)
app.include_router(enrollment.router)
app.include_router(student.router)
app.include_router(course.router)


