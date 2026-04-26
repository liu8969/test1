# ConvertPage.tsx

## 概述

文档格式转换页面组件，支持选择 Excel/Word 文档并转换为 JPEG 图片展示。

## 实现功能

- 文档选择：Select 下拉列出所有可转换文档（仅 xlsx/docx，过滤掉 pdf）
- 发起转换：点击"开始转换"调用 convertDocument API
- 转换结果展示：完成时逐页显示 JPEG 图片，失败时显示错误信息
- 图片预览：Ant Design Image 组件展示转换后的 JPEG（支持点击放大）
- 空状态提示：Select 的 options 为空时可转换文档自然为空列表

## 状态管理

| 状态 | 类型 | 说明 |
|------|------|------|
| docs | DocumentInfo[] | 全部文档列表 |
| selectedId | string \| null | 当前选中的文档 ID |
| result | ConversionResult \| null | 转换结果 |
| converting | boolean | 转换进行中 |

## 依赖

- `react.{useState, useEffect, useCallback}`
- `antd.{Card, Button, Select, Image, Spin, message, Space}` / `@ant-design/icons`
- `../api/client.{listDocuments, convertDocument, DocumentInfo, ConversionResult}`

## 注意事项

- 图片 URL 拼接为 `http://localhost:9000/documents/{path}`（MinIO 直连）——生产环境需改为预签名 URL
- `editableDocs` 过滤逻辑在组件内——仅 xlsx/docx 可转换
- Image 组件的 `fallback` 为 1x1 透明 PNG base64，图片加载失败时不显示破损图标
- 转换为同步请求——大文件可能在等待期间无进度反馈
- 无批量转换和取消转换功能
