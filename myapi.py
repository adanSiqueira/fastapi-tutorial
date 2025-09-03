from fastapi import FastAPI, Path, Query
from typing import Optional #standard library
from pydantic import BaseModel

app = FastAPI()

students = {
    1: {"name": "Alice",
        "age": 20,
        "class_name": "Math"},
    2: {"name": "Bob",
        "age": 22,
        "class_name":"Science"},
    3: {"name": "Charlie",
        "age": 23,
        "class_name": "History"}
}

class Student(BaseModel):
    name: str
    age: int
    class_name: str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    class_name: Optional[str] = None

@app.get("/")
def index():
    return {"message": "Hello, World!"}

#path parameter
@app.get("/students/{student_id}")
def get_student_by_id(student_id: int = Path(description="The ID of the student to retrieve", gt = 0)):
    student = students.get(student_id)
    if student:
        return student
    return {"error": "Student not found"}

#query parameter
@app.get("/get-by-name")
def get_student_by_name(student_name: Optional[str] = Query(None, description="The name of the student to retrieve")):
    if not student_name:
        return {"error": "Student name query parameter is required"}
    for student_id, student in students.items():
        if student["name"].lower() == student_name.lower():
            return student
    return {"error": "Student not found"}

@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id in students:
        return {"error": "Student ID already exists"}
    students[student_id] = student
    return students[student_id]

@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"error": "Student not found"}
    
    # if student.name is not None:
    #     students[student_id]["name"] = student.name
    # if student.age is not None:
    #     students[student_id]["age"] = student.age
    # if student.class_name is not None:
    #     students[student_id]["class_name"] = student.class_name

    update_data = student.model_dump(exclude_unset=True)  # Only include fields the user actually sent
    students[student_id].update(update_data)        # Merge the changes
    return students[student_id]

@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"error": "Student not found"}
    del students[student_id]
    return {"message": "Student deleted successfully"}