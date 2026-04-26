import io
from typing import Optional

import fitz  # PyMuPDF


class TextExtractor:
    """使用 PyMuPDF 从文字型 PDF 中提取文本"""

    def extract(self, pdf_data: bytes) -> str:
        doc = fitz.open(stream=pdf_data, filetype="pdf")
        texts = []
        for page in doc:
            texts.append(page.get_text())
        doc.close()
        return "\n".join(texts)

    def has_sufficient_text(self, pdf_data: bytes, min_chars: int = 50) -> bool:
        """判断 PDF 是否包含足够多的文字（>50 字符视为文字型 PDF）"""
        text = self.extract(pdf_data)
        return len(text.strip()) >= min_chars
