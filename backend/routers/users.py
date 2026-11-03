from fastapi import APIRouter, Depends, HTTPException
from schemas.user import UserCreate
from models.user import Users
from database import db_dependency
from security import auth

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/users")
def get_users(db = Depends(db_dependency)):
    try:
        users = db.query(Users).all()
        return users
    except Exception as e:
        print(f'error {e}')


@router.post("/register")
def create_user(user : UserCreate, db = Depends(db_dependency)):
    user_exist = db.query(Users).filter(Users.username == user.username).first()
    if user_exist:
        raise HTTPException(status_code=404, detail="User already exist")
    new_user = Users(username = user.username, password = auth.hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login_user(user : UserCreate, db = Depends(db_dependency)):
    user_exist = db.query(Users).filter(Users.username == user.username).first()
    if not user_exist:
        raise HTTPException(status_code=404, detail="Invalid credentials")
    if not auth.verify_password(user.password, user_exist.password):
        raise HTTPException(status_code=404, detail="invalid credentials")
    token = auth.create_token({"sub" : user_exist.username})
    return {"token" : token, "token_type": "bearer"}