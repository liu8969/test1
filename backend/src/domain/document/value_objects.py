from enum import Enum


class FileType(str, Enum):
    XLSX = "xlsx"
    DOCX = "docx"
    PDF = "pdf"
