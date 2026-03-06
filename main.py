from fastapi import FastAPI
# from Routers.students import router as student_router
# from Routers.teachers import router as teacher_router
from Routers import students, teachers

app = FastAPI(
    title="A CRUD API for Student-Teacher Management using FastAPI",
    version="1.0.0"
)

app.include_router(students.router)
app.include_router(teachers.router)


@app.get('/', tags=["Health"])
def health_check():
    return {'status' : 'running', 'message' : 'Student-Teacher Management API is live'}