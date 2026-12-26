from fastapi import FastAPI, Path, HTTPException, Query, Body
from pydantic import BaseModel, Field
from typing import Annotated, Optional
import json
from fastapi.responses import JSONResponse

app = FastAPI()


# pydantic class
class Student(BaseModel):
    id: Annotated[
        str, Field(..., description="Student id of the student", examples=["S001"])
    ]
    name: Annotated[str, Field(..., description="Student Name")]
    age: Annotated[
        int, Field(..., gt=0, lt=101, description="age of the student", examples=[10])
    ]
    Student_class: Annotated[int, Field(..., gt=0, lt=13)]
    roll: Annotated[int, Field(..., gt=0, lt=101)]
    Math_marks: Annotated[int, Field(..., ge=0, le=100)]
    English_marks: Annotated[int, Field(..., ge=0, le=100)]
    Science_marks: Annotated[int, Field(..., ge=0, le=100)]
    phone: Annotated[str, Field(..., examples=["01700000000"])]


# student update
class StudentUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None)]
    Student_class: Annotated[Optional[int], Field(default=None)]
    roll: Annotated[Optional[int], Field(default=None)]
    Math_marks: Annotated[Optional[int], Field(default=None)]
    English_marks: Annotated[Optional[int], Field(default=None)]
    Science_marks: Annotated[Optional[int], Field(default=None)]
    phone: Annotated[Optional[str], Field(default=None)]


# json theke student er data lode
def load_data():
    with open("students.json", "r") as f:
        data = json.load(f)
    return data


def save_data(data):
    with open("students.json", "w") as f:
        json.dump(data, f)


@app.get("/")
def hello():
    return "Student Management System API"


@app.get("/about")
def about():
    return "A fully functional API to manage our student records"


# shob studetnt er file show kore


@app.get("/view")
def view_students():
    data = load_data()
    return data


# id onujayi ekta student er data show korbe


@app.get("/view/{student_id}")
def view_student_by_id(
    student_id: str = Path(..., description="Student id of the student", example="S001")
):
    data = load_data()
    if student_id in data:
        return data[student_id]
    else:
        # return "Student Not Found!"
        raise HTTPException(status_code=404, detail="Student Not Fount!")


@app.get("/sort")
def view_sorted_student(
    sorted_by: str = Query(
        ...,
        description="Sort on the basis of student_class, age, roll, mark",
    ),
    order: str = Query("asc", description="chose order: asc or desc"),
):
    valid_fields = [
        "age",
        "Student_class",
        "roll",
        "Math_marks",
        "English_marks",
        "Science_marks",
    ]
    if sorted_by not in valid_fields:
        raise HTTPException(
            status_code=400, detail=f"Invalid field, select from{valid_fields}"
        )

    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order choose: asc or desc")

    data = load_data()
    sorted_data = list(data.values())
    if order == "asc":
        sorted_data.sort(key=lambda x: x[sorted_by])
    else:
        sorted_data.sort(key=lambda x: x[sorted_by], reverse=True)
    return sorted_data


@app.post("/create")
def create_student(student: Student):
    data = load_data()
    student_id = student.id

    if student_id in data:
        raise HTTPException(status_code=400, detail="Student already exists")

    data[student_id] = student.model_dump(exclude=["id"])
    # del data[student_id]["id"]

    save_data(data)
    return JSONResponse(
        status_code=201, content={"message": "Student created successfully"}
    )


@app.put("/edit/{student_id}")
def update_student(student_id: str, student: StudentUpdate):
    data = load_data()

    if student_id not in data:
        raise HTTPException(status_code=404, detail="Student are not found")

    data[student_id].update(student.model_dump(exclude_unset=True))
    save_data(data)
    return JSONResponse(
        status_code=200, content={"message": "Student Updated successfully"}
    )


@app.delete("/delete/{student_id}")
def delete_student(student_id: str):
    data = load_data()

    if student_id not in data:
        raise HTTPException(status_code=404, detail="Student are not found")

    del data[student_id]
    save_data(data)
    return JSONResponse(
        status_code=200, content={"message": "Student Deleted successfully"}
    )
