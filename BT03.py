from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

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


class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(registration: RegistrationCreate):

    # Kiểm tra học viên tồn tại
    student = None
    for s in students:
        if s["id"] == registration.student_id:
            student = s
            break

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )

    # Kiểm tra khóa học tồn tại
    course = None
    for c in courses:
        if c["id"] == registration.course_id:
            course = c
            break

    if course is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Course not found"
        )

    # Kiểm tra đăng ký trùng
    for item in registrations:
        if (
            item["student_id"] == registration.student_id
            and item["course_id"] == registration.course_id
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student already registered this course"
            )

    # Kiểm tra sĩ số khóa học
    enrolled = 0
    for item in registrations:
        if item["course_id"] == registration.course_id:
            enrolled += 1

    if enrolled >= course["capacity"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Course is full"
        )

    # Tạo đăng ký mới
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }

    registrations.append(new_registration)

    return {
        "message": "Registration created successfully",
        "data": new_registration
    }

"""
Input API nhận là gì?
API nhận dữ liệu từ Request Body gồm hai trường: student_id (mã học viên) và course_id (mã khóa học).

Output khi thành công trả về giá trị gì?
API trả về HTTP 201 Created, kèm thông báo đăng ký thành công và thông tin phiếu đăng ký vừa được tạo (id, student_id, course_id).

Output khi thất bại trả về giá trị gì?
API trả về thông báo lỗi phù hợp, ví dụ: học viên không tồn tại, khóa học không tồn tại, 
học viên đã đăng ký khóa học hoặc khóa học đã đủ sĩ số, cùng với mã trạng thái HTTP tương ứng (400 hoặc 404).
"""