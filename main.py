
import uvicorn
from fastapi import FastAPI
from routes import todo_router, index_router
from database.config import Base, engine

app = FastAPI(title="Todo App API", version="1.0.0")
app.include_router(index_router)
app.include_router(todo_router)

Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)

