from fastapi import APIRouter, Depends, HTTPException

from src.application.conversion_service import ConversionService
from src.application.document_service import DocumentService
from src.interfaces.api.dependencies import get_document_service, get_conversion_service

router = APIRouter()


@router.post("")
async def convert_document(
    document_id: str,
    doc_service: DocumentService = Depends(get_document_service),
    conversion_service: ConversionService = Depends(get_conversion_service),
):
    doc = await doc_service.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="文档不存在")

    task = await conversion_service.start_conversion(document_id)
    return {
        "task_id": task.id,
        "status": task.status.value,
        "image_paths": task.image_paths,
        "error_message": task.error_message,
    }
