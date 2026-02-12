from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.db_depends import get_async_db
from app.schemas import CommentCreate, CommentRead
from app.services import comment_service

router = APIRouter(prefix="/tasks/{task_id}/comments", tags=["comments"])


@router.post("/", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
async def add_comment(
    task_id: int,
    body: CommentCreate,
    session: AsyncSession = Depends(get_async_db),
):
    return await comment_service.add_comment(session, task_id, body)


@router.get("/", response_model=list[CommentRead])
async def list_comments(
    task_id: int,
    session: AsyncSession = Depends(get_async_db),
):
    return await comment_service.list_comments(session, task_id)
