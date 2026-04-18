import asyncio

from celery.result import AsyncResult
from fastapi import APIRouter
from starlette.websockets import WebSocket

from celery_config import celery_app

matching_router = APIRouter(tags=['Matching'])


@matching_router.get("/find")
async def find_match():
    result: AsyncResult = celery_app.send_task(
        "tasks.find_matching_providers",
        kwargs={"message": {"id": 123, "priority": "urgent"}}
    )
    return {"message": f"Matching initiated with task id {result.id}"}


@matching_router.get("/status")
async def find_match_status(task_id: str):
    result = AsyncResult(task_id)
    if result.ready():
        return {"status": "completed", "result": result.result}
    else:
        return {"status": "pending"}


@matching_router.websocket('/we/result/{task_id}')
async def get_matching_result(websocket: WebSocket, task_id: str):
    await websocket.accept()
    result = AsyncResult(task_id)
    while not result.ready():
        await asyncio.sleep(1)
    await websocket.send_text(f"Matching result: {result.result}")
