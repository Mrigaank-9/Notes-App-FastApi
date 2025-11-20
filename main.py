from fastapi import FastAPI
from app.controllers.note_controller import NoteController

def create_app():
    app = FastAPI()

    app.include_router(NoteController.router)
    
    return app


app = create_app()
