from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.document.entities import Document
from src.domain.document.repository import DocumentRepository
from src.domain.document.value_objects import FileType
from src.domain.shared.value_objects import DocumentId
from src.infrastructure.persistence.models import DocumentModel


class DocumentRepositoryImpl(DocumentRepository):
    def __init__(self, session: AsyncSession):
        self._session = session

    async def add(self, document: Document) -> Document:
        model = DocumentModel(
            id=document.id.value,
            filename=document.filename,
            file_type=document.file_type.value,
            storage_path=document.storage_path,
            created_at=document.created_at,
            updated_at=document.updated_at,
        )
        self._session.add(model)
        document.id = DocumentId(value=model.id)
        return document

    async def get_by_id(self, document_id: DocumentId) -> Optional[Document]:
        result = await self._session.execute(
            select(DocumentModel).where(DocumentModel.id == document_id.value)
        )
        model = result.scalar_one_or_none()
        if model is None:
            return None
        return self._to_entity(model)

    async def list_all(self) -> list[Document]:
        result = await self._session.execute(select(DocumentModel))
        models = result.scalars().all()
        return [self._to_entity(m) for m in models]

    async def delete(self, document_id: DocumentId):
        model = await self._session.get(DocumentModel, document_id.value)
        if model:
            await self._session.delete(model)

    def _to_entity(self, model: DocumentModel) -> Document:
        return Document(
            id=DocumentId(value=model.id),
            filename=model.filename,
            file_type=FileType(model.file_type),
            storage_path=model.storage_path,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )
