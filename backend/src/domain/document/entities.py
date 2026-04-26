from dataclasses import dataclass, field
from datetime import datetime

from src.domain.document.value_objects import FileType
from src.domain.shared.value_objects import DocumentId


@dataclass
class Document:
    id: DocumentId
    filename: str
    file_type: FileType
    storage_path: str
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def update_filename(self, new_name: str):
        self.filename = new_name
        self.updated_at = datetime.utcnow()
