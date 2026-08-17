from fastapi import APIRouter, Depends, Path
from services import require_admin
from schemas import ExamCreate

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
    dependencies=[Depends(require_admin)] 
)

@router.post("/exams")
def create_exam(exam: ExamCreate):
    return {"thông_báo": "Đã tạo ca thi"}

@router.patch("/exams/{exam_id}/lock")
def lock_exam(exam_id: int = Path(...)):
    return {"thông_báo": f"Đã khóa ca thi {exam_id}"}

@router.get("/results")
def get_all_results():
    return {"thông_báo": "Toàn bộ kết quả"}