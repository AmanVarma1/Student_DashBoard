from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()

@app.get('/')
def greet():
    return {'Hello'}

#Loading Json data with Helper function
def load_data():
    with open("students.json", "r") as file:
        return json.load(file)

@app.get('/student')
def student():
    return load_data()

### PATH PARAMETES
#student_id -> This is our Path Parameter.
@app.get("/student/{student_id}")
def get_id(
    student_id : str = Path(..., description='This is the ID of the student',
    examples=["S001"])
    ):
    data = load_data()

    if student_id not in data:
        raise HTTPException(
            status_code=404, 
            detail=f"Student with ID '{student_id}' does Not Found!"
        ) 
    return data[student_id]   #data[S001]



### QUERY PARAMETERS
@app.get("/filter")
def filter_student(
    course:str=Query(
        None, 
        description="Show only students in this course", 
        examples=["Python"]
        )):
    data = load_data()

    if course is None:
        return data

    filtered = {}
    for student_id, info in data.items():
        if info["course"].lower()== course.lower():
            filtered[student_id]=info
 
    return filtered

SORT_FIELDS = ["marks","age","name"]
SORT_ORDER = ["asc","desc"]

#http://127.0.0.1:8000/docs/sort?sort_by=marks,age,name&order=asc,desc
@app.get("/sort")
def sort_students(
    sort_by : str,
    order : str
):
    if sort_by not in SORT_FIELDS:
        raise HTTPException(
            status_code=404,
            detail=f"Invalid sort_by {sort_by}, choose from {SORT_FIELDS}"
        )
    if order not in SORT_ORDER:
        raise HTTPException(
            status_code = 404,
            detail=f"Invalid order {order}, choose from {SORT_ORDER}"
        )

    data = load_data()


    #Step-1 Turn the dictionary into a list, and putting the ID inside each student
    student = []
    for student_id, info in data.items():
        info["id"]=student_id
        student.append(info)
