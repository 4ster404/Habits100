from pydantic import BaseModel

class HabitCreate(BaseModel):
    title : str
    description : str | None = None
    isCompleted : bool = False