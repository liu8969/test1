from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
import io

from src.application.document_service import DocumentService
from src.domain.document.value_objects import FileType
from src.interfaces.api.dependencies import get_document_service
from src.interfaces.schemas.document_schema import DocumentResponse, DocumentListResponse

router = APIRouter()

ALLOWED_TYPES = {
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": FileType.XLSX,
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": FileType.DOCX,
    "application/pdf": FileType.PDF,
}


def _get_file_type(file: UploadFile) -> FileType:
    file_type = ALLOWED_TYPES.get(file.content_type)
    if file_type is None:
        raise HTTPException(
            status_code=400,
            detail=f"不支持的文件类型: {file.content_type}。仅支持 xlsx, docx, pdf",
        )
    return file_type


@router.get("", response_model=DocumentListResponse)
async def list_documents(service: DocumentService = Depends(get_document_service)):
    docs = await service.list_all()
    return DocumentListResponse(documents=[DocumentResponse(**d.__dict__) for d in docs])


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    service: DocumentService = Depends(get_document_service),
):
    file_type = _get_file_type(file)
    content = await file.read()
    doc = await service.upload(file.filename, file_type, content)
    return DocumentResponse(**doc.__dict__)


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: str,
    service: DocumentService = Depends(get_document_service),
):
    doc = await service.get(document_id)
    if doc is None:
        raise HTTPException(status_code=404, detail="文档不存在")
    return DocumentResponse(**doc.__dict__)


@router.get("/{document_id}/download")
async def download_document(
    document_id: str,
    service: DocumentService = Depends(get_document_service),
):
    try:
        filename, data = await service.download(document_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="文档不存在")

    media_types = {
        FileType.XLSX: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        FileType.DOCX: "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        FileType.PDF: "application/pdf",
    }

    doc = await service.get(document_id)
    content_type = media_types.get(FileType(doc.file_type), "application/octet-stream")

    return StreamingResponse(
        io.BytesIO(data),
        media_type=content_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.delete("/{document_id}")
async def delete_document(
    document_id: str,
    service: DocumentService = Depends(get_document_service),
):
    await service.delete(document_id)
    return {"status": "deleted"}
