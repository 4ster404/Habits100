from fastapi import APIRouter
from schemas.habit import habitCreate

router = APIRouter(tags=["create"])

@router.post("/")
def create_habit(habit : habitCreate):
    return {"message":"Hello, creating habit"}