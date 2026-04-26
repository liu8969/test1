# App.tsx

## 概述

根布局组件，定义应用的全局框架、导航菜单和路由表。使用 Ant Design Layout 组件实现顶部导航 + 内容区的经典布局。

## 实现功能

- 顶部导航栏：Logo（DocPlatform）+ 水平菜单（文档管理、格式转换、号码识别）
- 路由表定义：4 个路由映射（首页、编辑页、转换页、识别页）
- 布局容器：`maxWidth: 1400px` 居中内容区，`minHeight: 100vh` 全屏高度

## 路由表

| 路径 | 组件 | 说明 |
|------|------|------|
| `/` | HomePage | 文档上传与管理 |
| `/edit/:id` | EditorPage | Excel/Word 在线编辑 |
| `/convert` | ConvertPage | Excel/Word → JPEG 转换 |
| `/recognize` | RecognizePage | PDF 合同号/报关单号识别 |

## 依赖

- `react-router-dom.{Routes, Route, Link}`：路由与导航
- `antd.{Layout, Menu}`：UI 布局组件
- `@ant-design/icons.{FileTextOutlined, PictureOutlined, SearchOutlined}`：导航图标
- `./pages/{HomePage, EditorPage, ConvertPage, RecognizePage}`：页面组件

## 注意事项

- 导航菜单 `selectable={false}` 禁止菜单选中高亮，避免与当前路由不同步
- 使用 `Link` 而非 `useNavigate` 实现菜单跳转，语义更清晰且支持右键新标签
- 当前不包含登录/权限控制——所有页面公开可访问
