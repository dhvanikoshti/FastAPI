from config.db import Base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.orm import relationship

class Task(Base):
    __tablename__="tasks"

    id=Column(Integer,primary_key=True,index=True)
    title=Column(String(20),nullable=False)
    description=Column(String(100),nullable=True)
    is_completed=Column(Boolean,default=False,nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)

    owner = relationship("User", back_populates="tasks")
