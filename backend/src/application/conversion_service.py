import uuid

from src.application.document_service import DocumentService
from src.domain.conversion.entities import ConversionTask, ConversionStatus
from src.domain.shared.value_objects import DocumentId
from src.infrastructure.converters.libreoffice_converter import LibreOfficeConverter
from src.infrastructure.converters.jpeg_renderer import JpegRenderer
from src.infrastructure.file_storage.minio_adapter import MinioStorage


class ConversionService:
    def __init__(
        self,
        document_service: DocumentService,
        storage: MinioStorage,
        libreoffice: LibreOfficeConverter,
        renderer: JpegRenderer,
    ):
        self._doc_service = document_service
        self._storage = storage
        self._libreoffice = libreoffice
        self._renderer = renderer

    async def start_conversion(self, document_id: str) -> ConversionTask:
        task_id = str(uuid.uuid4())
        task = ConversionTask(id=task_id, document_id=DocumentId(value=document_id))
        task.start()

        try:
            doc = await self._doc_service.get(document_id)
            if doc is None:
                task.fail("文档不存在")
                return task

            file_data = await self._storage.download(doc.storage_path)

            pdf_data = self._libreoffice.convert_to_pdf(file_data, doc.filename)

            jpegs = self._renderer.render(pdf_data)

            image_paths = []
            for i, jpeg_data in enumerate(jpegs):
                path = f"{doc.storage_path}/jpeg/page_{i+1}.jpg"
                await self._storage.upload(path, jpeg_data, content_type="image/jpeg")
                image_paths.append(path)

            task.complete(image_paths)
        except Exception as e:
            task.fail(str(e))

        return task
