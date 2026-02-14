from fastapi import FastAPI, WebSocket
import asyncio
from backend.websocket_manager import manager
from backend.context_engine import interview_loop

app = FastAPI()


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await asyncio.sleep(1)
    except:
        manager.disconnect(websocket)


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(interview_loop())
