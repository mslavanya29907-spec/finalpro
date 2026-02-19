from sqlalchemy.orm import declarative_base
from database.db import engine
from sqlalchemy import String , Column , Integer


Base = declarative_base()

class Questions(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True, index=True)
    question = Column(String, nullable = False)



class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key = True, index = True)
    question = Column(String, nullable = False)
    answer = Column(String, nullable = False)