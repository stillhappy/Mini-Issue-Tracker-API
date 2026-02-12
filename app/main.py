import logging

from fastapi import FastAPI

from app.routers import api_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(name)s — %(message)s",
)

app = FastAPI(
    title="Mini Issue Tracker",
    version="0.1.0",
)

app.include_router(api_router)
