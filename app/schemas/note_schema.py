from datetime import datetime
from pydantic import BaseModel, Field

class NoteBase(BaseModel):
    title : str =  Field(..., min_length=1, max_length=255)
    content: str | None = None
    

class NoteCreate(NoteBase):
    pass 

class NoteUpdate(BaseModel):
    title: str | None
    content: str | None
    
class NoteResponse(BaseModel):
    id : int
    title: str
    content: str | None 
    created_at : datetime
    updated_at : datetime 
    
    class Config: # in order to return json 
        from_attributes = True

    
    