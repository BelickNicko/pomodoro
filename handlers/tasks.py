from fastapi import APIRouter, status, Depends

# from pydantic import BaseModel
# from fixtures import tasks as fixtures_tasks
from schema.task import TaskSchema

# from database.database import get_db_connection
from typing import Annotated
from repository import TaskRepository, TaskCache
from dependecy import get_tasks_repository, get_task_cache_repository, get_task_service
from service.task import TaskService

router = APIRouter(prefix="/task", tags=["task"])


# class TaskSchema(BaseModel):
#     name: str
#     pomodoro_count: int


@router.get("/all", response_model=list[TaskSchema])
async def get_tasks(task_service: Annotated[TaskService, Depends(get_task_service)]):
    # if tasks := task_cache.get_tasks():
    #     return tasks
    # else:
    #     tasks = task_repository.get_tasks()
    #     tasks_chema = [TaskSchema.model_validate(task) for task in tasks]
    #     task_cache.set_tasks(tasks_chema)
    #     return task_cache
    return task_service.get_tasks()


@router.post("/", response_model=TaskSchema)
async def create_task(
    task: TaskSchema, task_repository: Annotated[TaskRepository, Depends(get_tasks_repository)]
):
    # connection = get_db_connection()
    # cursor = connection.cursor()
    # cursor.execute(
    #     "INSERT INTO Tasks (name, pomodoro_count, category_id) VALUES (?,?,?)",
    #     (task.name, task.pomodoro_count, task.category_id),
    # )
    # connection.commit()
    # connection.close()
    task_id = task_repository.create_task(task)
    task.id = task_id
    return task


# @router.put("/{task_id}")
# async def update_task(task_id: int, name: str):
#     for task in fixtures_tasks:
#         if task["id"] == task_id:
#             task["name"] = name
#             return task


@router.patch("/{task_id}")
async def patch_task(
    task_id: int,
    name: str,
    task_repository: Annotated[TaskRepository, Depends(get_tasks_repository)],
):
    return task_repository.update_task_name(task_id, name)


@router.delete("/{task_id}")
async def delete_task(
    task_id: int,
    task_repository: Annotated[TaskRepository, Depends(get_tasks_repository)],
):

    task_repository.delete_task(task_id)
    return {"message": "task deleted successfull"}
