# main.py

## 概述

FastAPI 应用工厂模块，负责创建和配置 Web 应用实例。作为 DDD 接口层的入口，组装所有路由、中间件和启动事件。

## 实现功能

- 应用工厂：`create_app()` 函数创建并返回配置好的 FastAPI 实例
- CORS 中间件：允许 `http://localhost:5173`（Vite 前端）跨域访问
- 路由注册：挂载 5 个功能模块路由（health、documents、editing、conversions、recognitions）
- 启动事件：`on_startup` 自动创建数据库表（`Base.metadata.create_all`）
- API 文档标签分组：documents、editing、conversions、recognitions

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| 无参数 | — | `create_app()` 无外部参数 |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| FastAPI | FastAPI | 配置完成的 FastAPI 应用实例 |

### 路由表

| 前缀 | 标签 | 路由模块 |
|------|------|----------|
| `/api/health` | — | health |
| `/api/documents` | documents | documents, editing |
| `/api/conversions` | conversions | conversions |
| `/api/recognitions` | recognitions | recognitions |

## 依赖

- `fastapi.FastAPI` / `fastapi.middleware.cors.CORSMiddleware`
- `src.infrastructure.persistence.database.engine, Base`：数据库引擎和 ORM 基类
- `src.interfaces.api.routes.{health, documents, editing, conversions, recognitions}`

## 注意事项

- `create_app()` 是可复用的工厂，每次调用创建全新实例，适合测试隔离
- 启动事件 `on_startup` 使用 `engine.begin()` 确保 DDL 在事务中执行
- CORS 仅允许 `localhost:5173`，生产环境需改为实际域名
- editing 路由与 documents 共享 `/api/documents` 前缀
