from fastapi import APIRouter, Depends, HTTPException

from src.application.document_service import DocumentService
from src.application.recognition_service import RecognitionService
from src.domain.document.value_objects import FileType
from src.interfaces.api.dependencies import get_document_service, get_recognition_service

router = APIRouter()


@router.post("")
async def recognize_pdf(
    document_id: str,
    doc_service: DocumentService = Depends(get_document_service),
    recognition_service: RecognitionService = Depends(get_recognition_service),
):
    doc = await doc_service.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="文档不存在")

    if doc.file_type != FileType.PDF.value:
        raise HTTPException(status_code=400, detail="仅支持 PDF 文件识别")

    result = await recognition_service.recognize(document_id)
    return {
        "id": result.id,
        "document_id": str(result.document_id),
        "contract_numbers": result.contract_numbers,
        "customs_numbers": result.customs_numbers,
        "error_message": result.error_message,
    }
