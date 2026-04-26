from fastapi import APIRouter, Depends, HTTPException

from src.application.editing_service import EditingService
from src.domain.document.value_objects import FileType
from src.interfaces.api.dependencies import get_document_service, get_editing_service
from src.application.document_service import DocumentService

router = APIRouter()


@router.get("/{document_id}/content")
async def load_content(
    document_id: str,
    doc_service: DocumentService = Depends(get_document_service),
    editing_service: EditingService = Depends(get_editing_service),
):
    doc = await doc_service.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="文档不存在")

    try:
        content = await editing_service.load_content(document_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="文档文件不存在")

    return {"document_id": document_id, **content}


@router.put("/{document_id}/content")
async def save_content(
    document_id: str,
    content: dict,
    doc_service: DocumentService = Depends(get_document_service),
    editing_service: EditingService = Depends(get_editing_service),
):
    doc = await doc_service.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="文档不存在")

    try:
        await editing_service.save_content(document_id, content)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"status": "saved"}
