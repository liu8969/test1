import os
import tempfile
import subprocess
import shutil


class LibreOfficeConverter:
    """使用 LibreOffice headless 将 Office 文档转为 PDF"""

    @staticmethod
    def is_available() -> bool:
        return shutil.which("libreoffice") is not None

    def convert_to_pdf(self, input_data: bytes, filename: str) -> bytes:
        if not self.is_available():
            raise RuntimeError("LibreOffice 未安装，无法执行转换")

        with tempfile.TemporaryDirectory() as tmpdir:
            input_path = os.path.join(tmpdir, filename)
            with open(input_path, "wb") as f:
                f.write(input_data)

            subprocess.run(
                [
                    "libreoffice",
                    "--headless",
                    "--convert-to", "pdf",
                    "--outdir", tmpdir,
                    input_path,
                ],
                check=True,
                timeout=120,
                capture_output=True,
            )

            base, _ = os.path.splitext(filename)
            pdf_path = os.path.join(tmpdir, f"{base}.pdf")
            with open(pdf_path, "rb") as f:
                return f.read()

    def convert_to_pdf_fallback(self, input_data: bytes, filename: str) -> bytes:
        """不使用 LibreOffice 时的后备方案：直接将文件内容返回（调用方自行处理）"""
        raise RuntimeError("LibreOffice 不可用，无法转换")
