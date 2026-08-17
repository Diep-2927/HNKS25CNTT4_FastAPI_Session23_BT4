from fastapi import APIRouter, Depends, Path
from services import get_current_user, verify_ownership
from schemas import TokenData

router = APIRouter(
    dependencies=[Depends(get_current_user)]
)

@router.get("/exams")
def get_available_exams():
    return {"thông_báo": "Danh sách lịch thi"}

@router.get("/users/{user_id}/results")
def get_user_results(
    user_id: int = Path(...), 
    current_user: TokenData = Depends(get_current_user)
):
    verify_ownership(target_user_id=user_id, current_user=current_user)
    return {"thông_báo": f"Kết quả của người dùng {user_id}"}