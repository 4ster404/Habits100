from database import Base
from sqlalchemy import Integer, String, Column, Boolean

class HabitsDB(Base):
    __tablename__ = "HabitsDB"

    id = Column(Integer, primary_key= True, index= True)
    title = Column(String, nullable = False, )
    description = Column(String)
    isCompleted = Column(Boolean, default = False)