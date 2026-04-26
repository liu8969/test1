# EditorPage.tsx

## 概述

文档在线编辑页面组件，根据文件类型渲染 Excel 编辑器或 Word 编辑器，支持加载内容和保存修改。

## 实现功能

- 文档加载：通过 `getDocument` 和 `loadContent` 并行获取文档信息和内容
- Excel 编辑：`ExcelEditor` 子组件，以 HTML table + input 实现单元格编辑
- Word 编辑：`WordEditor` 子组件，以 textarea 实现纯文本编辑（Delta 格式转换）
- 保存功能：`handleSave` 调用 saveContent 将修改写回后端
- 文件类型路由：根据 `content.file_type` 自动选择编辑器
- 加载状态：Spin 组件覆盖加载中的 UI

## ExcelEditor 子组件

- Props: `cells`（二维数组）、`onChange`（回调）
- 渲染 HTML table，每个单元格为 input 元素
- `handleCellChange` 扩展行/列数组，填充 None（空单元格）
- 默认显示 10 行 × 8 列（即使数据更少）

## WordEditor 子组件

- Props: `delta`（Quill Delta JSON）、`onChange`（回调）
- 将 Delta ops 中非换行的 insert 拼接为纯文本
- 编辑后将文本按 `\n` 分割重建 Delta ops
- 丢失格式信息（粗体/斜体等）——简化为纯文本编辑

## 依赖

- `react.{useState, useEffect}`
- `react-router-dom.{useParams, useNavigate}`
- `antd.{Button, Spin, message, Space}` / `@ant-design/icons`
- `../api/client.{loadContent, saveContent, getDocument, DocumentInfo}`

## 注意事项

- 编辑器为简化实现：Excel 无公式/样式支持，Word 仅纯文本（格式属性会在加载和保存过程中丢失）
- WordEditor 将 Delta 格式降维为纯文本——加粗/斜体/下划线等信息无法保留
- 页面刷新后未保存的修改会丢失——未添加离开确认（beforeunload）
- `handleCellChange` 中 `{ v: value, m: value }` 将 v 和 m 设为相同值
