from abc import ABC, abstractmethod
from typing import Protocol

from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.document.repository import DocumentRepository
from src.infrastructure.persistence.database import async_session_factory
from src.infrastructure.persistence.repositories import DocumentRepositoryImpl


class UnitOfWork(ABC):
    document_repository: DocumentRepository

    async def __aenter__(self) -> "UnitOfWork":
        self._session: AsyncSession = async_session_factory()
        self.document_repository = DocumentRepositoryImpl(self._session)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            await self._session.rollback()
        else:
            await self._session.commit()
        await self._session.close()

    async def commit(self):
        await self._session.commit()

    async def rollback(self):
        await self._session.rollback()
