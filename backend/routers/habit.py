from fastapi import APIRouter, Depends, HTTPException
from schemas.habit import HabitCreate
from database import session, db_dependency
from models.habitdb import HabitsDB

router = APIRouter(prefix = "/habit", tags=["create"])

@router.post("/")
def create_habit(habit : HabitCreate, db = Depends(db_dependency)):
    new_habit = HabitsDB(**habit.model_dump())
    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)
    return new_habit

@router.get("/")
def get_habit(db = Depends(db_dependency)):
    try:
        habit = db.query(HabitsDB).all()
        return habit
    except Exception as e:
        print(f"Error {e}")

@router.get("/{id}")
def get_habit_by_id(id = int, db = Depends(db_dependency)):
    habitID = db.query(HabitsDB).filter(HabitsDB.id == id).first()
    if not habitID:
        raise HTTPException(status_code = 404, detail="Habit not found")
    return habitID

@router.put("/editHabit/{id}")
def edit_habit_by_id(habit : HabitCreate, id : int, db = Depends(db_dependency)):
    habit_exist = db.query(HabitsDB).filter(HabitsDB.id == id).first()
    if not habit_exist:
        raise HTTPException(status_code = 404, detail="Habit not found")
    habit_exist.title = habit.title
    habit_exist.description = habit.description
    habit_exist.isCompleted = habit.isCompleted
    db.commit()
    db.refresh(habit_exist)
    return habit_exist


    
    


#https://www.tiktok.com/@rei.dct/video/7682839719348096278?is_from_webapp=1&sender_device=pc cursos xd