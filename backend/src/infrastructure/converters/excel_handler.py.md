# excel_handler.py

## 概述

Excel 格式转换模块，实现 xlsx 二进制数据与 Luckysheet JSON 格式的双向转换。作为基础设施层的转换适配器。

## 实现功能

- xlsx → Luckysheet JSON：将 Excel 工作簿转为二维数组，每个单元格表示为 `{"v": value, "m": display_text}` 或 `None`
- Luckysheet JSON → xlsx：将二维数组写回 Excel 工作簿
- 类型感知：数值类型保留原始类型（int/float），其他转为字符串

## 输入

### to_json

| 参数 | 类型 | 说明 |
|------|------|------|
| data | bytes | xlsx 文件二进制数据 |

### from_json

| 参数 | 类型 | 说明 |
|------|------|------|
| data | list[list[dict | None]] | Luckysheet 二维数组格式 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| to_json | list[list[dict | None]] | Luckysheet 单元格数组 |
| from_json | bytes | xlsx 文件二进制数据 |

### 单元格 JSON 格式

```json
{"v": "实际值", "m": "显示文本"}
```

## 依赖

- `openpyxl`：Excel 文件读写
- `openpyxl.utils.get_column_letter`（已导入，预留用于列号转换）

## 注意事项

- 仅读取活动工作表（`wb.active`）——多工作表场景会丢失其他 sheet 数据
- 写入值时不保留原始样式（字体、颜色、边框等），保存后样式丢失
- 空单元格表示为 `None`
- `from_json` 创建的是新工作簿——不会合并回原始文件的其他 sheet 或元数据
