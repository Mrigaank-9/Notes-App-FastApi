from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.note_service import NoteService, NoteCreate, NoteUpdate
from app.schemas.note_schema import NoteResponse

class NoteController:
    router = APIRouter(prefix="/notes", tags=["notes"])
    
    @router.post("/", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
    def create_note(data: NoteCreate, db: Session = Depends(get_db)):
        return NoteService.create_notes(db, data)
    
    @router.get("/", response_model=list[NoteResponse], status_code=status.HTTP_200_OK)
    def show_all(db: Session = Depends(get_db)):
        return NoteService.show_notes_all(db)
    
    @router.get("/{note_id}", response_model=NoteResponse)
    def get_note_by_id(note_id: int, db: Session = Depends(get_db)):
        return NoteService.get_note_by_id(db, note_id)

    @router.put("/{note_id}", response_model=NoteResponse)
    def update_note(note_id: int, data: NoteUpdate, db: Session = Depends(get_db)):
        return NoteService.update_note_by_id(db, note_id, data)

    @router.delete("/{note_id}", status_code=status.HTTP_200_OK)
    def delete_note(note_id: int, db: Session = Depends(get_db)):
        return NoteService.delete_by_id(db, note_id)