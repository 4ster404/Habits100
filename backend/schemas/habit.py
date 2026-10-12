from pydantic import BaseModel

class habitCreate(BaseModel):
    title : str
    description : str = None
    isCompleted : bool = False