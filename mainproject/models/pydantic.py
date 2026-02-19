from pydantic import BaseModel

class Question(BaseModel):
    question : str

class HistoryResponse(BaseModel):
    id : int
    question : str
    answer : str
    
class Config:
    from_attributes = True