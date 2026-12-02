from pydantic import BaseModel,ConfigDict


class TaskCreate(BaseModel):
    title:str
    description:str | None =None
    is_completed:bool=False

class TaskResponse(BaseModel):
    id:int
    title:str
    description:str | None =None
    is_completed:bool

class TaskUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    title:str | None =None
    description:str | None =None
    is_completed:bool |None=None
    user_id: int