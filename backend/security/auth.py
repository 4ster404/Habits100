from passlib.context import CryptContext
from jose import jwt, JWTError
from security import config
from datetime import datetime, timedelta
from fastapi import HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from database import db_dependency
from models.user import Users 

context = CryptContext(schemes = ['argon2'], deprecated = "auto")

oauth2_token = OAuth2PasswordBearer("users/login")

def hash_password(password : str):
    return context.hash(password)

def verify_password(plain_password : str, hash_password : str):
    return context.verify(plain_password, hash_password)

def create_token(data : dict):
    copy_dict = data.copy()
    expire = datetime.utcnow()+timedelta(config.settings.access_token_expire_minutes)
    copy_dict.update({"exp" : expire})
    token = jwt.encode(copy_dict, config.settings.secret_key, algorithm = config.settings.algorithm)
    return token

def verify_token(token : int):
    try:
        payload = jwt.decode(token, config.settings.secret_key, algorithms=config.settings.algorithm)
        username = payload.get("sub")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def verify_username_db(token = Depends(oauth2_token), db = Depends(db_dependency)):
    username = verify_token(token)
    user = db.query(Users).filter(username == Users.username).first()
    if not user:
        return HTTPException(status_code=404, detail="user not found")
    return user