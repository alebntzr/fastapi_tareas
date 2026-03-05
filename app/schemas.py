from pydantic import BaseModel
from typing import Optional

class TaskBase(BaseModel):
    titulo: str
    descripcion: Optional[str] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    titulo: Optional[str] = None
    descripcion: Optional[str] = None
    completada: Optional[bool] = None

class TaskOut(TaskBase):
    id: int
    completada: bool

    class Config:
        from_attributes = True # Pydantic v2 (permite leer objetos SQLAlchemy)

class UserCreate(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'