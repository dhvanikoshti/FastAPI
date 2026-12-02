from pydantic import BaseModel, ConfigDict
from schema.taskschema import TaskResponse


class UserCreate(BaseModel):
    name: str
    email: str


class UserUpdate(BaseModel):
    name: str | None = None
    email: str | None = None


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: str
    tasks: list[TaskResponse] = []