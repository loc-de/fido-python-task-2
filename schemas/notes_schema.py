from pydantic import BaseModel
from uuid import UUID


class CreateNoteRequest(BaseModel):
    text: str


class NoteResponse(BaseModel):
    id: UUID
    text: str
