from fastapi import FastAPI
from routes.taskRouter import taskRouter
from routes.userRouter import Userrouter
from contextlib import asynccontextmanager
from config.db import Base,engine,db


@asynccontextmanager
async def lifespan(_:FastAPI):
   Base.metadata.create_all(bind=engine) 
   yield
   db.close()

app=FastAPI(title="User Tasks API", lifespan=lifespan)

@app.get("/")
def root():
    return {
        "message":"hello"
    }

app.include_router(taskRouter)
app.include_router(Userrouter)




