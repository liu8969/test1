# HomePage.tsx

## 概述

文档管理首页组件，提供文档上传、列表展示和删除功能。作为平台的主入口页面。

## 实现功能

- 文档上传：Ant Design Upload 组件 + 自定义 customRequest 上传
- 文档列表：Ant Design Table 展示所有文档（文件名、类型标签、上传时间、操作）
- 文档删除：Popconfirm 二次确认后调用 deleteDocument
- 编辑跳转：点击编辑按钮跳转到 `/edit/:id`
- 类型标签：xlsx=绿色、docx=蓝色、pdf=红色
- 文件类型过滤：accept 属性限制仅允许 xlsx/docx/pdf

## 状态管理

| 状态 | 类型 | 说明 |
|------|------|------|
| docs | DocumentInfo[] | 文档列表 |
| loading | boolean | 加载/上传中状态 |

## 依赖

- `react.{useState, useEffect, useCallback}`
- `react-router-dom.useNavigate`
- `antd.{Button, Table, Upload, Popconfirm, message, Space, Tag}` / `@ant-design/icons`
- `../api/client.{listDocuments, uploadDocument, deleteDocument, DocumentInfo}`

## 注意事项

- `handleUpload` 使用 `UploadProps['customRequest']` 类型签名（修复过 TS2769 错误）
- 上传成功后通过 `options.onSuccess?.('ok')` 通知 Upload 组件，失败同理
- 文件类型仅前端 accept 属性过滤，后端会再次校验
- `created_at` 字段直接展示原始字符串——可格式化显示
