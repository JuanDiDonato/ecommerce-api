from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.config.database import start_database
from app.routers.router import router as main_router

actual_path: Path = Path(__file__).resolve().parent
STATIC_FILES_PATH: str = str(actual_path).replace("app", "static")

@asynccontextmanager
async def lifespan(app: FastAPI):
    await start_database()
    yield

def create_static_folder() -> Path:
    static_path: Path = Path(STATIC_FILES_PATH)
    static_path.mkdir(exist_ok=True)
    return static_path


app: FastAPI = FastAPI(lifespan=lifespan)
app.include_router(main_router, prefix="/api")
app.mount("/images", StaticFiles(directory=create_static_folder()))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)