from Data.data_operations import load_data, save_data
from fastapi import HTTPException,APIRouter, Path
from starlette.responses import JSONResponse


router = APIRouter(prefix="/student",tags=["Student"])


@router.get('/profile/{student_roll_no}',tags=["Student"])
def get_profile(student_roll_no : str = Path(description="Enter your Roll No.", examples=[("AL001"),("CS002")])):
    data = load_data()
    if student_roll_no.upper() not in data:
        raise HTTPException(status_code=404, detail=f'Student (Roll No.= {student_roll_no}) does not exist')

    return data[student_roll_no.upper()]


