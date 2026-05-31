

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.config import get_db
from database.model import Todo as TodoModel
from database.orm import ORMBase
from schemas.todo import Todo, TodoCreate, TodoUpdate
from starlette import status

router = APIRouter(prefix="/todo", tags=["todo"])


@router.get("/", response_model=list[Todo], status_code=status.HTTP_200_OK)
async def get_todos(db: Session = Depends(get_db)):
    return ORMBase(db).get_all()


@router.get("/{todo_id}", response_model=Todo, status_code=status.HTTP_200_OK)
async def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = ORMBase(db).get(todo_id)
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


@router.post("/", response_model=Todo, status_code=status.HTTP_201_CREATED)
async def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    db_todo = TodoModel(**todo.model_dump())
    return ORMBase(db).create(db_todo)


@router.put("/{todo_id}", response_model=Todo, status_code=status.HTTP_200_OK)
async def update_todo(todo_id: int, todo: TodoUpdate, db: Session = Depends(get_db)):
    db_todo = TodoModel(**todo.model_dump())
    updated = ORMBase(db).update(todo_id, db_todo)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return updated


@router.delete("/{todo_id}", status_code=status.HTTP_200_OK)
async def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    deleted = ORMBase(db).delete(todo_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return {"message": f"Todo {todo_id} deleted"}

