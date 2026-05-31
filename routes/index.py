from fastapi import APIRouter

router = APIRouter(prefix="", tags=["api"])


@router.get("/")
async def root():
    return {"message": "Welcome to the Todo App API!"}

