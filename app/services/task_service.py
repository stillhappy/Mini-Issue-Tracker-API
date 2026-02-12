from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Task
from app.schemas import TaskCreate, TaskListParams, TaskUpdate
from app.services.user_service import ensure_user_exists


async def create_task(session: AsyncSession, data: TaskCreate) -> Task:
    await ensure_user_exists(session, data.author_id)
    if data.assignee_id is not None:
        await ensure_user_exists(session, data.assignee_id)

    task = Task(**data.model_dump())
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task


async def get_task(session: AsyncSession, task_id: int) -> Task:
    task = await session.get(Task, task_id)
    if task is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


async def list_tasks(session: AsyncSession, params: TaskListParams) -> list[Task]:
    stmt = select(Task)

    if params.status is not None:
        stmt = stmt.where(Task.status == params.status)
    if params.author_id is not None:
        stmt = stmt.where(Task.author_id == params.author_id)
    if params.assignee_id is not None:
        stmt = stmt.where(Task.assignee_id == params.assignee_id)
    if params.search:
        stmt = stmt.where(Task.title.ilike(f"%{params.search}%"))

    stmt = stmt.order_by(Task.created_at.desc())
    result = await session.execute(stmt)
    return list(result.scalars().all())


async def update_task(session: AsyncSession, task_id: int, data: TaskUpdate) -> Task:
    task = await get_task(session, task_id)

    update_data = data.model_dump(exclude_unset=True)
    if not update_data:
        return task

    if "assignee_id" in update_data and update_data["assignee_id"] is not None:
        await ensure_user_exists(session, update_data["assignee_id"])

    for field, value in update_data.items():
        setattr(task, field, value)

    task.updated_at = datetime.now(timezone.utc)

    await session.commit()
    await session.refresh(task)
    return task


async def delete_task(session: AsyncSession, task_id: int) -> None:
    task = await get_task(session, task_id)
    await session.delete(task)
    await session.commit()
