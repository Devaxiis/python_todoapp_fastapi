
import logging
from typing import Any, Union
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from database.config import get_db
from database.model import Todo
from sqlalchemy import and_, or_

obj_type_hint = Todo
obj_type_hints = list[Todo] | list

class ORMBase:
    def __init__(self, db: Session):
        self.db = db

    def create(self, obj_in: obj_type_hint) -> obj_type_hint:
        try:
            self.db.add(obj_in)
            self.db.commit()
            self.db.refresh(obj_in)
            return obj_in
        except IntegrityError as e:
            logging.error(f"Integrity error: {e}")
            self.db.rollback()
            raise

    def get(self, id: int) -> Union[obj_type_hint, None]:
        return self.db.query(Todo).filter(Todo.id == id).first()

    def get_all(self) -> obj_type_hints:
        return self.db.query(Todo).all()

    def update(self, id: int, obj_in: obj_type_hint) -> Union[obj_type_hint, None]:
        db_obj = self.get(id)
        if not db_obj:
            return None
        for key, value in vars(obj_in).items():
            setattr(db_obj, key, value)
        self.db.commit()
        self.db.refresh(db_obj)
        return db_obj

    def delete(self, id: int) -> bool:
        db_obj = self.get(id)
        if not db_obj:
            return False
        self.db.delete(db_obj)
        self.db.commit()
        return True