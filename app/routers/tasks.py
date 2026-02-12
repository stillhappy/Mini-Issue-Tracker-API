from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_depends import get_async_db
from app.models import TaskStatus
from app.schemas import TaskCreate, TaskListParams, TaskRead, TaskUpdate
from app.services import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    body: TaskCreate,
    session: AsyncSession = Depends(get_async_db),
):
    return await task_service.create_task(session, body)


@router.get("", response_model=list[TaskRead])
async def list_tasks(
    status_filter: TaskStatus | None = Query(None, alias="status"),
    author_id: int | None = None,
    assignee_id: int | None = None,
    search: str | None = None,
    session: AsyncSession = Depends(get_async_db),
):
    params = TaskListParams(
        status=status_filter,
        author_id=author_id,
        assignee_id=assignee_id,
        search=search,
    )
    return await task_service.list_tasks(session, params)


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    task_id: int,
    session: AsyncSession = Depends(get_async_db),
):
    return await task_service.get_task(session, task_id)


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: int,
    body: TaskUpdate,
    session: AsyncSession = Depends(get_async_db),
):
    return await task_service.update_task(session, task_id, body)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    session: AsyncSession = Depends(get_async_db),
):
    await task_service.delete_task(session, task_id)
