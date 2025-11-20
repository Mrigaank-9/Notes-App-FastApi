from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.models.note import Note
from app.schemas.note_schema import NoteCreate, NoteUpdate


class NoteService:

    @staticmethod
    def create_notes(db: Session, data: NoteCreate):
        """Create a new note"""
        try:
            note = Note(**data.model_dump())
            db.add(note)
            db.commit()
            db.refresh(note)
            return note
        except SQLAlchemyError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error creating note in database",
            )

    @staticmethod
    def show_notes_all(db: Session):
        """Return all notes"""
        return db.query(Note).order_by(Note.created_at.desc()).all()

    @staticmethod
    def get_note_by_id(db: Session, note_id: int):
        """Return note by ID"""
        note = db.query(Note).filter(Note.id == note_id).first()

        if not note:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Note with id {note_id} not found",
            )
        return note

    @staticmethod
    def update_note_by_id(db: Session, note_id: int, data: NoteUpdate):
        note = NoteService.get_note_by_id(db, note_id)

        updated_data = data.model_dump(exclude_unset=True)

        for key, value in updated_data.items():
            setattr(note, key, value)

        try:
            db.commit()
            db.refresh(note)
            return note
        except SQLAlchemyError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error updating note in database",
            )

    @staticmethod
    def delete_by_id(db: Session, note_id: int):
        note = NoteService.get_note_by_id(db, note_id)

        try:
            db.delete(note)
            db.commit()
            return {"message": "Note deleted successfully"}
        except SQLAlchemyError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error deleting note from database",
            )
