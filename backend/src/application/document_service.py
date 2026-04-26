from dataclasses import dataclass
from typing import Optional

from src.domain.document.entities import Document
from src.domain.document.value_objects import FileType
from src.domain.shared.value_objects import DocumentId
from src.infrastructure.file_storage.minio_adapter import MinioStorage
from src.infrastructure.persistence.unit_of_work import UnitOfWork


@dataclass
class DocumentDTO:
    id: str
    filename: str
    file_type: str
    storage_path: str
    created_at: str
    updated_at: str

    @classmethod
    def from_entity(cls, doc: Document) -> "DocumentDTO":
        return cls(
            id=str(doc.id),
            filename=doc.filename,
            file_type=doc.file_type.value,
            storage_path=doc.storage_path,
            created_at=doc.created_at.isoformat(),
            updated_at=doc.updated_at.isoformat(),
        )


class DocumentService:
    def __init__(self, uow: UnitOfWork, storage: MinioStorage):
        self._uow = uow
        self._storage = storage

    async def upload(self, filename: str, file_type: FileType, content: bytes) -> DocumentDTO:
        doc_id = DocumentId.generate()
        storage_path = f"{doc_id}/{filename}"

        await self._storage.upload(storage_path, content)

        document = Document(
            id=doc_id,
            filename=filename,
            file_type=file_type,
            storage_path=storage_path,
        )

        async with self._uow as uow:
            await uow.document_repository.add(document)
            await uow.commit()

        return DocumentDTO.from_entity(document)

    async def get(self, document_id: str) -> Optional[DocumentDTO]:
        async with self._uow as uow:
            doc = await uow.document_repository.get_by_id(DocumentId(value=document_id))
            if doc is None:
                return None
            return DocumentDTO.from_entity(doc)

    async def list_all(self) -> list[DocumentDTO]:
        async with self._uow as uow:
            docs = await uow.document_repository.list_all()
            return [DocumentDTO.from_entity(d) for d in docs]

    async def download(self, document_id: str) -> tuple[str, bytes]:
        async with self._uow as uow:
            doc = await uow.document_repository.get_by_id(DocumentId(value=document_id))
            if doc is None:
                raise FileNotFoundError(f"Document {document_id} not found")
            data = await self._storage.download(doc.storage_path)
            return doc.filename, data

    async def delete(self, document_id: str):
        async with self._uow as uow:
            doc = await uow.document_repository.get_by_id(DocumentId(value=document_id))
            if doc:
                await self._storage.delete(doc.storage_path)
                await uow.document_repository.delete(DocumentId(value=document_id))
                await uow.commit()
