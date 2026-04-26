import tempfile
import os
from pathlib import Path

from pdf2image import convert_from_bytes


class JpegRenderer:
    """使用 pdf2image (poppler) 将 PDF 渲染为高保真 JPEG"""

    def __init__(self, dpi: int = 300):
        self._dpi = dpi

    def render(self, pdf_data: bytes) -> list[bytes]:
        images = convert_from_bytes(
            pdf_data,
            dpi=self._dpi,
            fmt="jpeg",
            jpegopt={"quality": 90, "optimize": True},
        )

        result = []
        for img in images:
            with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
                img.save(tmp.name, "JPEG", quality=90, optimize=True)
                tmp.seek(0)
                result.append(tmp.read())
            os.unlink(tmp.name)

        return result
