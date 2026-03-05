from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import models
from ..schemas import TaskCreate, TaskUpdate, TaskOut
from ..deps import get_db
from ..auth_deps import get_current_user

router = APIRouter(
    prefix='/tasks',
    tags=['Tasks']
)

# Crear tarea
@router.post('/tasks', response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def crear_task(payload: TaskCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    task = models.Task(
        titulo=payload.titulo,
        descripcion=payload.descripcion,
        completada=False,
        owner_id=current_user.id
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

#Listar tareas
@router.get('/tasks', response_model=list[TaskOut])
def listar_tasks(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return (
        db.query(models.Task)
        .filter(models.Task.owner_id == current_user.id)
        .order_by(models.Task.id.desc())
        .all()
    )

# Obtener 1 tarea
@router.get('/tasks/{task_id}', response_model=TaskOut)
def obtener_task(task_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task no encontrada')
    return task

# Actualizar o modificar una tarea
@router.put('/tasks/{task_id}', response_model=TaskOut)
def actualizar_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task NO encontrada')

    if payload.titulo is not None:
        task.titulo = payload.titulo
    if payload.descripcion is not None:
        task.descripcion = payload.descripcion
    if payload.completada is not None:
        task.completada = payload.completada

    db.commit()
    db.refresh(task)
    return task

# Eliminar una tarea
@router.delete('/tasks/{task_id}', status_code=status.HTTP_204_NO_CONTENT)
def eliminar_task(task_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    task = db.query(models.Task).filter(models.Task.id == task_id, models.Task.owner_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail='Task no encontrada')

    db.delete(task)
    db.commit()
    return None