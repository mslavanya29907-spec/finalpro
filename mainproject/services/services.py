from sqlalchemy.orm import Session
from models.table import Questions, History
from sqlalchemy.orm import Session
 
def ask_question(db:Session, question : str):
    data = Questions( question= question)

    db.add(data)
    db.commit()
    db.refresh(data)

    return data

def save_history(db: Session, question: str, answer: str):
    record = History(question=question, answer=answer)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_all_history(db:Session):
    return db.query(History).all()