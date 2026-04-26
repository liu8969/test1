import uuid

from src.application.document_service import DocumentService
from src.domain.recognition.entities import RecognitionResult
from src.domain.shared.value_objects import DocumentId
from src.infrastructure.file_storage.minio_adapter import MinioStorage
from src.infrastructure.recognizers.text_extractor import TextExtractor
from src.infrastructure.recognizers.ocr_recognizer import OcrRecognizer
from src.infrastructure.recognizers.number_extractor import NumberExtractor


class RecognitionService:
    def __init__(
        self,
        document_service: DocumentService,
        storage: MinioStorage,
        text_extractor: TextExtractor,
        ocr_recognizer: OcrRecognizer,
        number_extractor: NumberExtractor,
    ):
        self._doc_service = document_service
        self._storage = storage
        self._text_extractor = text_extractor
        self._ocr_recognizer = ocr_recognizer
        self._number_extractor = number_extractor

    async def recognize(self, document_id: str) -> RecognitionResult:
        result_id = str(uuid.uuid4())
        result = RecognitionResult(id=result_id, document_id=DocumentId(value=document_id))

        try:
            doc = await self._doc_service.get(document_id)
            if doc is None:
                result.error_message = "文档不存在"
                return result

            pdf_data = await self._storage.download(doc.storage_path)

            if self._text_extractor.has_sufficient_text(pdf_data):
                text = self._text_extractor.extract(pdf_data)
            else:
                text = self._ocr_recognizer.recognize(pdf_data)
                if not text:
                    result.error_message = "OCR 识别失败：PDF 可能为纯空白页或 PaddleOCR 未安装"
                    return result

            contracts, customs = self._number_extractor.extract(text)
            result.contract_numbers = contracts
            result.customs_numbers = customs

        except Exception as e:
            result.error_message = str(e)

        return result
