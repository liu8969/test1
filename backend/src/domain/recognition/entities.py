import re
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from src.domain.shared.value_objects import DocumentId


CONTRACT_NUMBER_PATTERN = re.compile(r"[A-Z]{2}\d{8}-\d{2}")
CUSTOMS_NUMBER_PATTERN = re.compile(r"\d{18}")


@dataclass(frozen=True)
class ContractNumber:
    value: str

    def __post_init__(self):
        if not CONTRACT_NUMBER_PATTERN.fullmatch(self.value):
            raise ValueError(f"无效的合同号格式: {self.value}，应为 XXYYYYMMDD-NN")

    def __str__(self) -> str:
        return self.value


@dataclass(frozen=True)
class CustomsDeclarationNumber:
    value: str

    def __post_init__(self):
        if not CUSTOMS_NUMBER_PATTERN.fullmatch(self.value):
            raise ValueError(f"无效的报关单号格式: {self.value}，应为 18 位数字")

    @property
    def customs_code(self) -> str:
        """前 4 位为海关代码"""
        return self.value[:4]

    def __str__(self) -> str:
        return self.value


@dataclass
class RecognitionResult:
    id: str
    document_id: DocumentId
    contract_numbers: list[str] = field(default_factory=list)
    customs_numbers: list[str] = field(default_factory=list)
    error_message: Optional[str] = None
    created_at: datetime = field(default_factory=datetime.utcnow)
