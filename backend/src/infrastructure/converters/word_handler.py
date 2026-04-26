import io
from typing import Any

from docx import Document


class WordHandler:
    @staticmethod
    def to_delta(data: bytes) -> dict[str, Any]:
        """将 docx 二进制数据转为 Quill Delta JSON 格式"""
        doc = Document(io.BytesIO(data))
        ops = []

        for para in doc.paragraphs:
            if para.runs:
                for run in para.runs:
                    attrs = {}
                    if run.bold:
                        attrs["bold"] = True
                    if run.italic:
                        attrs["italic"] = True
                    if run.underline:
                        attrs["underline"] = True

                    op: dict[str, Any] = {"insert": run.text}
                    if attrs:
                        op["attributes"] = attrs
                    ops.append(op)
            ops.append({"insert": "\n"})

        return {"ops": ops}

    @staticmethod
    def from_delta(delta: dict[str, Any]) -> bytes:
        """将 Quill Delta JSON 写回 docx 二进制数据"""
        doc = Document()
        ops = delta.get("ops", [])

        current_para = doc.add_paragraph()
        for op in ops:
            insert = op.get("insert", "")
            if insert == "\n":
                current_para = doc.add_paragraph()
                continue

            attrs = op.get("attributes", {})
            run = current_para.add_run(insert)
            if attrs.get("bold"):
                run.bold = True
            if attrs.get("italic"):
                run.italic = True
            if attrs.get("underline"):
                run.underline = True

        buffer = io.BytesIO()
        doc.save(buffer)
        return buffer.getvalue()
