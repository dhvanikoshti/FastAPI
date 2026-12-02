from fastapi import APIRouter,status,Depends
from schema.taskschema import TaskCreate,TaskResponse,TaskUpdate
from services.task import task_create,all_tasks,remove_task,get_task,update_task
from config.auth import check_token


taskRouter=APIRouter(prefix="/task",tags=['Tasks'])

@taskRouter.post("",response_model=TaskResponse,status_code=status.HTTP_201_CREATED)
def taskcreate(payload:TaskCreate,user_id:int,
    _: None = Depends(check_token)):
    return task_create(user_id,payload)

@taskRouter.get("",response_model=list[TaskResponse])
def tasks(user_id: int, _: None = Depends(check_token)):
    return all_tasks(user_id)

@taskRouter.get("/{id}",response_model=TaskResponse)
def task(id:int,user_id:int,_: None = Depends(check_token)):
    return get_task(user_id,id)

@taskRouter.patch("/{id}",response_model=TaskResponse)
def edit_task(id:int,user_id:int,payload:TaskUpdate,_: None = Depends(check_token)):
    return update_task(user_id,id,payload)

@taskRouter.delete("/{id}")
def delete_task(id:int,user_id:int,_: None = Depends(check_token)):
    return remove_task(user_id,id)

    

