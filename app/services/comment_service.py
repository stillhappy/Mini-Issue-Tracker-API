from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Comment
from app.schemas import CommentCreate
from app.services.task_service import get_task
from app.services.user_service import ensure_user_exists


async def add_comment(session: AsyncSession, task_id: int, data: CommentCreate) -> Comment:
    await get_task(session, task_id)
    await ensure_user_exists(session, data.author_id)

    comment = Comment(task_id=task_id, author_id=data.author_id, text=data.text)
    session.add(comment)
    await session.commit()
    await session.refresh(comment)
    return comment


async def list_comments(session: AsyncSession, task_id: int) -> list[Comment]:
    await get_task(session, task_id)

    stmt = (
        select(Comment)
        .where(Comment.task_id == task_id)
        .order_by(Comment.created_at.asc())
    )
    result = await session.execute(stmt)
    return list(result.scalars().all())
