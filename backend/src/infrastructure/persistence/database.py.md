# database.py

## 概述

数据库引擎与 ORM 基础设施模块，负责创建 SQLAlchemy 异步引擎、会话工厂和声明式基类。作为基础设施层的数据库入口。

## 实现功能

- 异步引擎创建：通过 `create_async_engine` 连接 PostgreSQL（asyncpg 驱动）
- 会话工厂：`async_session_factory` 提供异步会话实例
- 声明式基类：`Base`（DeclarativeBase）供所有 ORM 模型继承
- 会话生成器：`get_session()` 作为 FastAPI 依赖项提供请求级会话（可选，当前用 Unit of Work 管理）

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| settings.database_url | str | 异步数据库连接字符串（从 config 读取） |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| engine | AsyncEngine | SQLAlchemy 异步引擎 |
| async_session_factory | async_sessionmaker | 异步会话工厂 |
| Base | DeclarativeBase | ORM 模型基类 |
| get_session() | AsyncSession | 异步会话生成器（FastAPI 依赖项） |

## 依赖

- `sqlalchemy.ext.asyncio`：异步引擎、会话
- `sqlalchemy.orm.DeclarativeBase`：声明式基类
- `src.config.settings`：数据库配置

## 注意事项

- `echo=True` 会打印所有 SQL 语句，生产环境应关闭
- 连接池由 SQLAlchemy 默认管理（pool_size=5, max_overflow=10），高并发需调整
- 数据库表创建在 `main.py` 的 `on_startup` 中通过 `Base.metadata.create_all` 完成，生产环境应用 Alembic 迁移
