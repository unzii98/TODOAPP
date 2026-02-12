from fastapi import APIRouter, Depends
from dependencies import verify_token

todos_router = APIRouter(
    prefix="/todos",
    tags=["Todos"],
    dependencies=[Depends(verify_token)]
)

@todos_router.get("")
def get_todos():
    return []

@todos_router.post("")
def create_todo(todo: dict):
    return todo
