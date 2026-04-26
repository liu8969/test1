# RecognizePage.tsx

## 概述

PDF 号码识别页面组件，支持选择 PDF 文档并识别其中的合同号和报关单号。

## 实现功能

- PDF 文档选择：Select 下拉仅列出 PDF 文档
- 发起识别：调用 recognizePdf API
- 结果展示：合同号（蓝色 Tag）和报关单号（绿色 Tag）分类展示
- 空状态处理：PDF 列表为空时显示"暂无 PDF 文档，请先上传"
- 错误处理：识别失败时通过 error_message 展示原因

## 状态管理

| 状态 | 类型 | 说明 |
|------|------|------|
| docs | DocumentInfo[] | 全部文档列表 |
| selectedId | string \| null | 当前选中的 PDF ID |
| result | RecognitionResult \| null | 识别结果 |
| recognizing | boolean | 识别进行中 |

## 依赖

- `react.{useState, useEffect, useCallback}`
- `antd.{Card, Button, Select, Tag, Spin, message, Space, Typography}` / `@ant-design/icons`
- `../api/client.{listDocuments, recognizePdf, DocumentInfo, RecognitionResult}`

## 注意事项

- `pdfDocs` 过滤仅含 pdf 类型的文档
- `notFoundContent="暂无 PDF 文档，请先上传"` 提示用户先上传 PDF
- 号码列表为空时显示"未识别到"（Text type="secondary"）而非不展示
- 识别为同步请求——大量页数 PDF 可能在等待期间无进度反馈
- 未展示识别到的号码在 PDF 原文中的位置（无文本高亮定位）
