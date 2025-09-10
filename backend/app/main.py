from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel
from app.database import SessionLocal
from . import models, schemas, database, crud, auth
from .deps import get_db
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Gestor de Tareas")


origins = [

    "http://localhost:5173",  

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


models.Base.metadata.create_all(bind=database.engine)

@app.post("/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = crud.get_user_by_email(db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)


@app.post("/token", response_model=schemas.Token)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """Inicio de sesión, devuelve un token de acceso."""
    user = crud.get_user_by_email(db, form_data.username)
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/tasks", response_model=list[schemas.TaskOut])
def list_tasks(
    state: str | None = None,
    priority: int | None = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Lista de tareas del usuario actual, con filtros opcionales."""
    tasks = crud.get_tasks(db, owner_id=current_user.id, state=state, priority=priority)
    return tasks


@app.post("/tasks", response_model=schemas.TaskOut)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Crea una nueva tarea para el usuario actual."""
    return crud.create_task(db, owner_id=current_user.id, task=task)


@app.get("/tasks/{task_id}", response_model=schemas.TaskOut)
def get_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Obtiene una tarea específica del usuario actual."""
    t = crud.get_task(db, task_id=task_id, owner_id=current_user.id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    return t


@app.put("/tasks/{task_id}", response_model=schemas.TaskOut)
def update_task(
    task_id: int,
    changes: schemas.TaskUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Actualiza una tarea específica del usuario actual."""
    t = crud.get_task(db, task_id=task_id, owner_id=current_user.id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    return crud.update_task(db, t, changes)


@app.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    """Elimina una tarea específica del usuario actual."""
    t = crud.get_task(db, task_id=task_id, owner_id=current_user.id)
    if not t:
        raise HTTPException(status_code=404, detail="Task not found")
    crud.delete_task(db, t)
    return {"detail": "Task deleted successfully"}
