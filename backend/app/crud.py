from sqlalchemy.orm import Session

from . import models, schemas, auth


def get_user_by_email(db: Session, email: str):
    """
    Obtiene un usuario por su email.
    
    :param db: Sesión de la base de datos.
    :param email: Email del usuario a buscar.
    :return: Objeto User o None si no existe.
    """
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    """
    Crea un nuevo usuario con contraseña hasheada.
    
    :param db: Sesión de la base de datos.
    :param user: Datos del nuevo usuario.
    :return: Objeto User recién creado.
    """
    hashed = auth.get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        hashed_password=hashed,
        full_name=user.full_name
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_tasks(
    db: Session,
    owner_id: int,
    skip: int = 0,
    limit: int = 100,
    state: str = None,
    priority: int = None
):
    """
    Obtiene las tareas de un usuario, con filtros opcionales.
    
    :param db: Sesión de la base de datos.
    :param owner_id: ID del usuario propietario.
    :param skip: Número de registros a saltar (paginación).
    :param limit: Número máximo de registros a devolver.
    :param state: Filtrar por estado de tarea (opcional).
    :param priority: Filtrar por prioridad (opcional).
    :return: Lista de tareas.
    """
    q = db.query(models.Task).filter(models.Task.owner_id == owner_id)

    if state:
        q = q.filter(models.Task.state == state)
    if priority:
        q = q.filter(models.Task.priority == priority)

    return q.offset(skip).limit(limit).all()


def get_task(db: Session, task_id: int, owner_id: int):
    """
    Obtiene una tarea específica por ID y dueño.
    
    :param db: Sesión de la base de datos.
    :param task_id: ID de la tarea.
    :param owner_id: ID del usuario propietario.
    :return: Objeto Task o None si no existe.
    """
    return (
        db.query(models.Task)
        .filter(models.Task.id == task_id, models.Task.owner_id == owner_id)
        .first()
    )


def create_task(db: Session, owner_id: int, task: schemas.TaskCreate):
    """
    Crea una nueva tarea para un usuario.
    
    :param db: Sesión de la base de datos.
    :param owner_id: ID del usuario propietario.
    :param task: Datos de la nueva tarea.
    :return: Objeto Task recién creado.
    """
    db_task = models.Task(**task.dict(), owner_id=owner_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def update_task(db: Session, task_obj: models.Task, changes: schemas.TaskUpdate):
    """
    Actualiza los campos de una tarea existente.
    
    :param db: Sesión de la base de datos.
    :param task_obj: Objeto Task a modificar.
    :param changes: Campos a actualizar (opcionalmente parciales).
    :return: Objeto Task actualizado.
    """
    for key, value in changes.dict(exclude_unset=True).items():
        setattr(task_obj, key, value)
    db.commit()
    db.refresh(task_obj)
    return task_obj


def delete_task(db: Session, task_obj: models.Task) -> bool:
    """
    Elimina una tarea existente.
    
    :param db: Sesión de la base de datos.
    :param task_obj: Objeto Task a eliminar.
    :return: True si se eliminó correctamente.
    """
    db.delete(task_obj)
    db.commit()
    return True
