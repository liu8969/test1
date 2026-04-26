from abc import ABC, abstractmethod
from typing import Optional

from src.domain.document.entities import Document
from src.domain.shared.value_objects import DocumentId


class DocumentRepository(ABC):
    @abstractmethod
    async def add(self, document: Document) -> Document:
        ...

    @abstractmethod
    async def get_by_id(self, document_id: DocumentId) -> Optional[Document]:
        ...

    @abstractmethod
    async def list_all(self) -> list[Document]:
        ...

    @abstractmethod
    async def delete(self, document_id: DocumentId):
        ...
