from fastapi import APIRouter, Depends, HTTPException
from schemas.habit import HabitCreate
from database import session, db_dependency
from models.habitdb import HabitsDB
from security import auth

router = APIRouter(prefix = "/habit", tags=["create"])

@router.post("/create-habit")
def create_habit(habit : HabitCreate, db = Depends(db_dependency), current_user = Depends(auth.verify_username_db)):
    new_habit = HabitsDB(**habit.model_dump(), user_id = current_user.id)
    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)
    return new_habit

@router.get("/get-habit")
def get_habit(db = Depends(db_dependency), current_user = Depends(auth.verify_username_db)):
    try:
        habit = db.query(HabitsDB).filter(current_user.id == HabitsDB.user_id).all()
        return habit
    except Exception as e:
        print(f"Error {e}")

@router.get("/{id}")
def get_habit_by_id(id = int, db = Depends(db_dependency), current_user = Depends(auth.verify_username_db)):
    habitID = db.query(HabitsDB).filter(HabitsDB.id == id).first()
    if habitID.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if not habitID:
        raise HTTPException(status_code = 404, detail="Habit not found")
    return habitID

@router.put("/editHabit/{id}")
def edit_habit_by_id(habit : HabitCreate, id : int, db = Depends(db_dependency), current_user = Depends(auth.verify_username_db)):
    habit_exist = db.query(HabitsDB).filter(HabitsDB.id == id).first()
    if habit_exist.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if not habit_exist:
        raise HTTPException(status_code = 404, detail="Habit not found")
    for key, value in habit.model_dump().items():
        setattr(habit_exist, key, value)
    db.commit()
    db.refresh(habit_exist)
    return habit_exist

@router.delete("/delete-habit/{id}")
def delete_habit(id : int, db = Depends(db_dependency), current_user = Depends(auth.verify_username_db)):
    habit_exist = db.query(HabitsDB).filter(HabitsDB.id == id).first()
    if habit_exist.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if not habit_exist:
        raise HTTPException(status_code= 404, detail="No such habit found")
    db.delete(habit_exist)
    db.commit()
    return {"message":"Habit deleted"}


    
    


#https://www.tiktok.com/@rei.dct/video/7682839719348096278?is_from_webapp=1&sender_device=pc cursos xd