from pydantic import BaseModel, Field

class BookCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    author: str = Field(..., min_length=1, max_length=255)
    year: int = Field(..., ge=0, le=3000)

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    year: int

    class Config:
        from_attributes = True
