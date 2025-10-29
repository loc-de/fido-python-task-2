from fastapi import APIRouter, HTTPException, Query
from schemas.notes_schema import *
from services.notes_service import *

router = APIRouter()


@router.post('/notes', response_model=NoteResponse)
async def create_note_endpoint(note: CreateNoteRequest):
    note_id = create_note(note.text)

    return NoteResponse(
        id=note_id,
        text=note.text
    )


@router.get('/notes/{note_id}', response_model=NoteResponse)
def get_note_endpoint(note_id: UUID):
    text = get_note(note_id)

    if not text:
        raise HTTPException(status_code=404, detail='note not found')

    return NoteResponse(
        id=note_id,
        text=text
    )


@router.get('/search', response_model=list[NoteResponse])
def search_notes_endpoint(q: str = Query(...)):
    notes = search_notes(q)

    return [
        NoteResponse(id=n['id'], text=n['text'])
        for n in notes
    ]
