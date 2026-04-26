import io
from typing import Optional

import fitz  # PyMuPDF


class OcrRecognizer:
    """对扫描件/图片型 PDF 执行 OCR 文字识别

    使用 PaddleOCR 进行中文 OCR。若 PaddleOCR 不可用则降级为返回空字符串。
    """

    def __init__(self):
        self._ocr = None

    def _get_ocr(self):
        if self._ocr is None:
            try:
                from paddleocr import PaddleOCR
                self._ocr = PaddleOCR(use_angle_cls=True, lang="ch")
            except ImportError:
                self._ocr = False
        return self._ocr if self._ocr is not False else None

    def recognize(self, pdf_data: bytes) -> str:
        """对 PDF 每一页进行 OCR，返回拼接后的文本"""
        ocr = self._get_ocr()
        if ocr is None:
            return ""

        doc = fitz.open(stream=pdf_data, filetype="pdf")
        texts = []

        for page in doc:
            pix = page.get_pixmap(dpi=200)
            img_bytes = pix.tobytes("png")

            result = ocr.ocr(img_bytes, cls=True)
            if result and result[0]:
                page_text = " ".join(line[1][0] for line in result[0])
                texts.append(page_text)

        doc.close()
        return "\n".join(texts)
