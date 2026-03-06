from fastapi import Path, HTTPException, APIRouter, Query
from starlette.responses import JSONResponse
from Data.data_operations import load_data, save_data
from Schemas.students import Student
from Schemas.studentUpdate import UpdateStudent

router = APIRouter(prefix="/teacher",tags=["Teacher"])


@router.get('/view_all_students',tags=["Teacher"])
def view():
    data = load_data()
    if not data:
        return {"message" : "No Data Found!"}
    else:
        return data



@router.get('/search_student/{student_roll_no}',tags=["Teacher"])
def search(student_roll_no : str = Path(description="Enter the Roll No. of the Student", examples=[("AL001"),("CS002")])):
    data = load_data()
    if student_roll_no.upper() not in data:
        raise HTTPException(status_code=404, detail=f'Student (Roll No.= {student_roll_no}) does not exist')

    return data[student_roll_no.upper()]



@router.post('/create_new_student',tags=["Teacher"])
def create(student : Student):

    data = load_data()
    existing_email = [i["email"] for i in data.values()]

    if student.roll_no.upper() in data or student.email.lower() in existing_email:
        raise HTTPException(status_code=409, detail=f'Student with this credentials already exists')

    data[student.roll_no.upper()] = student.model_dump(exclude={'roll_no'})

    save_data(data)
    return JSONResponse(status_code=200, content={'message' : f'Student with Roll no. ({student.roll_no.upper()}) created Successfully'})



@router.put("/update_student_profile/{student_roll_no}")
def update_profile(student_roll_no : str, student_update : UpdateStudent):
    data = load_data()

    if student_roll_no.upper() not in data:
        raise HTTPException(status_code=404, detail=f'Student (Roll No.= {student_roll_no.upper()}) does not exist')
    
    student_existing_info = data[student_roll_no.upper()]

    student_updated_into = student_update.model_dump(exclude_unset=True)

    for key, value in student_updated_into.items():
        student_existing_info[key] = value

    data[student_roll_no.upper()] = student_existing_info

    save_data(data)

    return JSONResponse(status_code=200, content={'message' : f"Student {student_roll_no} Updated Successfully."})



@router.delete("/delete_student/{student_roll_no}")
def delete_student(student_roll_no : str = Path(description="Enter Roll No. of the Student")):
    data = load_data()

    if student_roll_no.upper() not in data:
        raise HTTPException(status_code=404, detail=f'Student (Roll No.= {student_roll_no.upper()}) does not exist')
    
    del data[student_roll_no.upper()]
    save_data(data)

    return JSONResponse(status_code=200, content={'message' : f"Student {student_roll_no.upper()} Deleted Successfully."})