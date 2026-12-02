from schema.taskschema import TaskCreate,TaskResponse,TaskUpdate
from models.taskmodel import Task
from config.db import db
from fastapi import HTTPException,status


def task_create(user_id:int,payload:TaskCreate):
    task=Task(title=payload.title,
              description=payload.description,
              is_completed=payload.is_completed,user_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def all_tasks(user_id:int):
    tasks=db.query(Task).filter(Task.user_id==user_id).all()
    if not tasks:
        raise HTTPException(status_code=404,detail="Not Found")
    return tasks

def get_task(user_id:int,id:int):
    task=db.query(Task).filter(Task.user_id==user_id,Task.id==id).first()
    if not task:
        raise HTTPException(status_code=404,detail="Not Found")
    return task

def remove_task(user_id:int,id:int):
    task=db.query(Task).filter(Task.user_id==user_id,Task.id==id).first()
    if not task:
        raise HTTPException(status_code=404,detail="Not Found")
    db.delete(task)
    db.commit()
    return {
        "message": "Deleted Successfully"
    }

def update_task(user_id:int,id:int,payload:TaskUpdate):
    task=db.query(Task).filter(Task.user_id==user_id,Task.id==id).first()
    updates = payload.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(task, key, value)  #It dynamically updates an object's attribute.

    db.commit()
    db.refresh(task)
    return task
    

    



    

