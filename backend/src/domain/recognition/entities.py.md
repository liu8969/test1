# entities.py

## 概述

识别聚合模块，定义 `ContractNumber`、`CustomsDeclarationNumber` 值对象和 `RecognitionResult` 实体。用于 PDF 号码识别的结果建模和格式校验。

## 实现功能

- 合同号格式校验：正则 `[A-Z]{2}\d{8}-\d{2}`，如 `LZ20260409-01`
- 报关单号格式校验：正则 `\d{18}`，18 位纯数字
- 海关代码提取：报关单号前 4 位为海关代码，通过 property 获取
- 识别结果聚合：包含合同号列表、报关单号列表和错误信息
- 不可变性：值对象 frozen=True，创建后不可改

## 输入

### ContractNumber

| 参数 | 类型 | 说明 |
|------|------|------|
| value | str | 合同号字符串，必须符合 `XXYYYYMMDD-NN` 格式 |

### CustomsDeclarationNumber

| 参数 | 类型 | 说明 |
|------|------|------|
| value | str | 报关单号字符串，必须为 18 位数字 |

### RecognitionResult

| 参数 | 类型 | 说明 |
|------|------|------|
| id | str | 识别结果唯一标识 |
| document_id | DocumentId | 关联的 PDF 文档 ID |
| contract_numbers | list[str] | 识别到的合同号列表 |
| customs_numbers | list[str] | 识别到的报关单号列表 |
| error_message | Optional[str] | 错误信息（默认 None） |

## 输出

| 类/方法 | 返回值 | 说明 |
|---------|--------|------|
| ContractNumber.__str__() | str | 合同号字符串 |
| CustomsDeclarationNumber.__str__() | str | 报关单号字符串 |
| CustomsDeclarationNumber.customs_code | str | 前 4 位海关代码 |

## 依赖

- `re`（标准库）：正则匹配
- `dataclasses` / `datetime`（标准库）
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象

## 注意事项

- `ContractNumber` 和 `CustomsDeclarationNumber` 构造时即校验格式，不合法则抛出 `ValueError`
- 正则常量 `CONTRACT_NUMBER_PATTERN` 和 `CUSTOMS_NUMBER_PATTERN` 为模块级变量，使用 `fullmatch`（非 `search`），确保完整字符串匹配
- OCR 后处理可能需要容错变体识别（如 0/O、1/l），当前严格匹配可能漏报
