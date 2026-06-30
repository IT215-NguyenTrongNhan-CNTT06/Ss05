from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]


class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):

    # Kiểm tra đăng ký trùng
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student has already enrolled in this course."
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }

"""
Lỗi logic của code gốc
API gốc không kiểm tra xem cặp (student_id, course_id) đã tồn tại trong danh sách enrollments hay chưa.
Vì vậy, mỗi lần gọi POST /enrollments, chương trình đều thêm một bản ghi mới bằng enrollments.append(new_enrollment),
dẫn đến một học viên có thể đăng ký cùng một khóa học nhiều lần,
vi phạm quy tắc nghiệp vụ "mỗi học viên chỉ được đăng ký một khóa học một lần".
"""