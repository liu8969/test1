from typing import Any

from src.application.document_service import DocumentService
from src.domain.document.value_objects import FileType
from src.infrastructure.converters.excel_handler import ExcelHandler
from src.infrastructure.converters.word_handler import WordHandler
from src.infrastructure.file_storage.minio_adapter import MinioStorage
from src.infrastructure.persistence.unit_of_work import UnitOfWork


class EditingService:
    def __init__(self, document_service: DocumentService, uow: UnitOfWork, storage: MinioStorage):
        self._doc_service = document_service
        self._uow = uow
        self._storage = storage

    async def load_content(self, document_id: str) -> dict[str, Any]:
        doc = await self._doc_service.get(document_id)
        if doc is None:
            raise FileNotFoundError(f"Document {document_id} not found")

        data = await self._storage.download(doc.storage_path)

        file_type = FileType(doc.file_type)
        if file_type == FileType.XLSX:
            cells = ExcelHandler.to_json(data)
            return {"file_type": "xlsx", "cells": cells}
        elif file_type == FileType.DOCX:
            delta = WordHandler.to_delta(data)
            return {"file_type": "docx", "delta": delta}
        else:
            return {"file_type": doc.file_type}

    async def save_content(self, document_id: str, content: dict[str, Any]):
        doc = await self._doc_service.get(document_id)
        if doc is None:
            raise FileNotFoundError(f"Document {document_id} not found")

        file_type = FileType(doc.file_type)
        if file_type == FileType.XLSX:
            cells = content.get("cells", [])
            data = ExcelHandler.from_json(cells)
        elif file_type == FileType.DOCX:
            delta = content.get("delta", {"ops": []})
            data = WordHandler.from_delta(delta)
        else:
            raise ValueError("不支持编辑此文件类型")

        await self._storage.upload(doc.storage_path, data)
        return {"status": "saved"}
