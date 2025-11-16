import logging
from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base

LOG = logging.getLogger(__name__)
DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ecommerce"

# 'echo=True' es útil para ver los comandos SQL que se ejecutan
async_engine = create_async_engine(DATABASE_URL, echo=True)
Base = declarative_base()

# expire_on_commit=False es útil para mantener los objetos en caché después del commit
AsyncSessionLocal = async_sessionmaker(
    async_engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Función asíncrona para iniciar la base de datos (crear tablas)
# Necesitas importar tus modelos aquí para que Base.metadata los conozca
async def start_database():
    LOG.info("Init database")
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    LOG.info("Database started successfully")

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session