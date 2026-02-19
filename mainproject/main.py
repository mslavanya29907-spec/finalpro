from fastapi import FastAPI
from routes.routes import router
from database.db import engine
from models.table import Base
app = FastAPI()

app.include_router(router)

Base.metadata.create_all(bind=engine)