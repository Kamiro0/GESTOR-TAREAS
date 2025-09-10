from enum import Enum
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class TaskState(str, Enum):
    """Estados posibles de una tarea."""
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"



class UserCreate(BaseModel):
    """Modelo para crear un nuevo usuario."""
    email: EmailStr
    password: str = Field(..., min_length=6)
    full_name: Optional[str]


class UserOut(BaseModel):
    """Modelo para devolver datos de usuario."""
    id: int
    email: EmailStr
    full_name: Optional[str]

    class Config:
        from_attributes = True


class Token(BaseModel):
    """Modelo de token de autenticación."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Modelo para representar datos dentro del token."""
    email: Optional[str] = None


class TaskBase(BaseModel):
    """Modelo base de una tarea (campos comunes)."""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    priority: int = Field(2, ge=1, le=3)  
    state: TaskState = TaskState.pending


class TaskCreate(TaskBase):
    """Modelo para crear una nueva tarea."""
    pass


class TaskUpdate(BaseModel):
    """Modelo para actualizar una tarea existente (campos opcionales)."""
    title: Optional[str]
    description: Optional[str]
    priority: Optional[int]
    state: Optional[TaskState]


class TaskOut(TaskBase):
    """Modelo para devolver datos completos de una tarea."""
    id: int
    owner_id: int

    class Config:
        orm_mode = True
