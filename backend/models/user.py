from sqlalchemy import Integer, Column, String
from database import Base

class Users(Base):
    __tablename__ = "Users"

    id = Column(Integer, nullable= False, primary_key=True, index=True)
    username = Column(String, nullable= False, unique= True)
    password = Column(String, nullable= False)
