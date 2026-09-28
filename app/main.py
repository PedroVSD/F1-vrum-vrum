from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import settings

from .driver import Driver


def create_app() -> FastAPI:
    app = FastAPI(title="F1 API", debug=settings.debug)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(api_router, prefix="/api/v1")
    return app


app = create_app()


@app.get("/")
async def root():
    return {"Message": "Hello from f1-api"}


@app.get("/goat")
async def max():
    user_1 = Driver("Max", 3, "RBR")
    return user_1.name
