from fastapi import APIRouter, Depends
from models.pydantic import Question, HistoryResponse 
from services.rag import pipeline
from services.services import save_history, get_all_history
from sqlalchemy.orm import Session
from database.deb import get_db
router = APIRouter()


@router.post("/ask")
def ask_question(data:Question, db: Session = Depends(get_db)):
    result = pipeline(data.question)
    save_history(db, data.question, result)
    return{"answer":result}

@router.get("/history", response_model = list[HistoryResponse])
def fetch_history(db:Session = Depends(get_db)):
    return get_all_history(db)
     