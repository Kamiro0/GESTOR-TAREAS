import enum
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Enum
from sqlalchemy.orm import relationship

from .database import Base

class TaskState(str, enum.Enum):
    """Estados posibles de una tarea en la base de datos."""
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"


class User(Base):
    """Modelo de usuario para la base de datos."""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)

    # Relación con tareas
    tasks = relationship("Task", back_populates="owner")


class Task(Base):
    """Modelo de tarea para la base de datos."""
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    priority = Column(Integer, default=2)  # 1 = Alta, 2 = Media, 3 = Baja
    state = Column(Enum(TaskState), default=TaskState.pending)

    # Relación con usuario propietario
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="tasks")
