from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from src.domain.shared.value_objects import DocumentId


class ConversionStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class ConversionTask:
    id: str
    document_id: DocumentId
    status: ConversionStatus = ConversionStatus.PENDING
    image_paths: list[str] = field(default_factory=list)
    error_message: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def start(self):
        self.status = ConversionStatus.PROCESSING
        self.updated_at = datetime.utcnow()

    def complete(self, image_paths: list[str]):
        self.status = ConversionStatus.COMPLETED
        self.image_paths = image_paths
        self.updated_at = datetime.utcnow()

    def fail(self, error: str):
        self.status = ConversionStatus.FAILED
        self.error_message = error
        self.updated_at = datetime.utcnow()
