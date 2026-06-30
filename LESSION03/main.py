from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(
    title="Bui Ngoc Hang",
    version="1.2.3"
)

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

id_dang_ky_tu_tang = 2

class dki(BaseModel):
    student_id: int 
    course_id: int

@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def xuly(a: dki):
    global id_dang_ky_tu_tang

    flag = False
    for i in students:
        if i["id"] == a.student_id:
            flag = True
            break
    if flag == False:
        raise HTTPException(
            status_code=404,
            detail="Sv khong ton tai"
        )
    
    flag1 = False
    suc_chua = 0
    for i in courses:
        if i["id"] == a.course_id:
            flag1 = True
            suc_chua = i["capacity"]
            break
    if flag1 == False:
        raise HTTPException(
            status_code=404,
            detail="Khoa hoc khong ton tai"
        )

    for i in registrations:
        if i["student_id"] == a.student_id and i["course_id"] == a.course_id:
            raise HTTPException(
                status_code=400,
                detail="Student already registered this course"
            )

    so_luong_da_dang_ky = 0
    for i in registrations:
        if i["course_id"] == a.course_id:
            so_luong_da_dang_ky = so_luong_da_dang_ky + 1
            
    if so_luong_da_dang_ky >= suc_chua:
        raise HTTPException(
            status_code=400,
            detail="Course is full"
        )

    id_dang_ky_tu_tang = id_dang_ky_tu_tang + 1
    thong_tin_moi = {
        "id": id_dang_ky_tu_tang,
        "student_id": a.student_id,
        "course_id": a.course_id
    }
    
    registrations.append(thong_tin_moi)
    return thong_tin_moi
