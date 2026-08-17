from pydantic import BaseModel

class Todo(BaseModel):
    id : int
    message : str
    is_completed: bool = False
    
    