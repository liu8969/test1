from src.application.document_service import DocumentService
from src.application.editing_service import EditingService
from src.application.conversion_service import ConversionService
from src.application.recognition_service import RecognitionService
from src.infrastructure.converters.libreoffice_converter import LibreOfficeConverter
from src.infrastructure.converters.jpeg_renderer import JpegRenderer
from src.infrastructure.file_storage.minio_adapter import MinioStorage
from src.infrastructure.persistence.unit_of_work import UnitOfWork
from src.infrastructure.recognizers.text_extractor import TextExtractor
from src.infrastructure.recognizers.ocr_recognizer import OcrRecognizer
from src.infrastructure.recognizers.number_extractor import NumberExtractor

_uow = UnitOfWork()
_storage = MinioStorage()
_libreoffice = LibreOfficeConverter()
_renderer = JpegRenderer(dpi=300)
_text_extractor = TextExtractor()
_ocr_recognizer = OcrRecognizer()
_number_extractor = NumberExtractor()

_document_service = DocumentService(uow=_uow, storage=_storage)
_editing_service = EditingService(document_service=_document_service, uow=_uow, storage=_storage)
_conversion_service = ConversionService(
    document_service=_document_service,
    storage=_storage,
    libreoffice=_libreoffice,
    renderer=_renderer,
)
_recognition_service = RecognitionService(
    document_service=_document_service,
    storage=_storage,
    text_extractor=_text_extractor,
    ocr_recognizer=_ocr_recognizer,
    number_extractor=_number_extractor,
)


def get_document_service() -> DocumentService:
    return _document_service


def get_editing_service() -> EditingService:
    return _editing_service


def get_conversion_service() -> ConversionService:
    return _conversion_service


def get_recognition_service() -> RecognitionService:
    return _recognition_service
