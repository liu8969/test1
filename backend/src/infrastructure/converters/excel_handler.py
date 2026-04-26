import io
from typing import Any

import openpyxl
from openpyxl.utils import get_column_letter


class ExcelHandler:
    @staticmethod
    def to_json(data: bytes) -> list[list[dict[str, Any] | None]]:
        """将 xlsx 二进制数据转为 Luckysheet 兼容的 JSON 格式"""
        wb = openpyxl.load_workbook(io.BytesIO(data))
        ws = wb.active
        rows = []

        for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column):
            row_data = []
            for cell in row:
                if cell.value is None:
                    row_data.append(None)
                else:
                    row_data.append({
                        "v": str(cell.value) if not isinstance(cell.value, (int, float)) else cell.value,
                        "m": str(cell.value),
                    })
            rows.append(row_data)

        wb.close()
        return rows

    @staticmethod
    def from_json(data: list[list[dict[str, Any] | None]]) -> bytes:
        """将 Luckysheet JSON 格式写回 xlsx 二进制数据"""
        wb = openpyxl.Workbook()
        ws = wb.active

        for row_idx, row in enumerate(data, start=1):
            for col_idx, cell_data in enumerate(row, start=1):
                if cell_data is not None and "v" in cell_data:
                    ws.cell(row=row_idx, column=col_idx, value=cell_data["v"])

        buffer = io.BytesIO()
        wb.save(buffer)
        wb.close()
        return buffer.getvalue()
