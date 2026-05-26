from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel, Field

app = FastAPI()
note_db = []

class Note(BaseModel):
    title: str = Field(min_length = 1)
    content: str = Field(min_length = 5)

health_router = APIRouter(prefix = "/api", tags = ["Health"])

@health_router.get("/health")
def health_check():
    return {"Status": "ok"}

note_router = APIRouter(prefix = "/api", tags = ["Notes"])

@note_router.post("/notes")
def create_notes(note: Note):
    note_db.append(note)
    return {"Note": note}

@note_router.get("/notes")
def check_notes():
    return {"Notes": note_db}

@note_router.get("/notes/{note_id}")
def id_notes(note_id: int):
    if note_id < 0 or note_id >= len(note_db):
        raise HTTPException(status_code = 404, detail = f"Id couldn't found...")
    return {"Id": note_db[note_id]}

app.include_router(note_router)
app.include_router(health_router)