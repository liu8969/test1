import uuid
from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentId:
    value: str

    @classmethod
    def generate(cls) -> "DocumentId":
        return cls(value=str(uuid.uuid4()))

    def __str__(self) -> str:
        return self.value
