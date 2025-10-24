from fastapi import FastAPI, HTTPException
from models import students
from schemas import Student

app = FastAPI(title="Student Management API")

# 🏠 Root
@app.get("/")
def home():
    return {"message": "Welcome to the Student API!"}


# 📋 Get all students
@app.get("/students")
def get_students():
    return students


# 🔍 Get one student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")


# ➕ Add new student
@app.post("/students")
def add_student(student: Student):
    students.append(student.dict())
    return {"message": "Student added successfully", "student": student}


# ✏️ Update student info
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for index, student in enumerate(students):
        if student["id"] == student_id:
            students[index] = updated_student.dict()
            return {"message": "Student updated", "student": updated_student}
    raise HTTPException(status_code=404, detail="Student not found")


# ❌ Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Student deleted"}
    raise HTTPException(status_code=404, detail="Student not found")
