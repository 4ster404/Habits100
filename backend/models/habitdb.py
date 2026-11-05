from database import Base
from sqlalchemy import Integer, String, Column, Boolean, ForeignKey

class HabitsDB(Base):
    __tablename__ = "HabitsDB"

    id = Column(Integer, primary_key= True, index= True)
    title = Column(String, nullable = False)
    description = Column(String)
    isCompleted = Column(Boolean, default = False)
    user_id = Column(Integer, ForeignKey("Users.id"))