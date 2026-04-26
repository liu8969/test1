# models.py

## 概述

SQLAlchemy ORM 模型模块，定义 `documents` 表的映射。作为基础设施层的持久化模型，负责领域实体到数据库表的结构映射。

## 实现功能

- 表映射：`DocumentModel` 映射到 `documents` 表
- 主键：UUID 字符串主键，自动生成默认值
- 时间戳：`created_at` 和 `updated_at` 使用数据库 `now()` 函数作为默认值，`updated_at` 自动更新
- 字段约束：filename 最大 255 字符，file_type 最大 10 字符，storage_path 最大 512 字符

## 字段定义

| 字段 | SQLAlchemy 类型 | 数据库类型 | 约束 |
|------|----------------|-----------|------|
| id | String(36) | VARCHAR(36) | 主键，默认 uuid4 |
| filename | String(255) | VARCHAR(255) | NOT NULL |
| file_type | String(10) | VARCHAR(10) | NOT NULL |
| storage_path | String(512) | VARCHAR(512) | NOT NULL |
| created_at | DateTime | TIMESTAMP | server_default=now() |
| updated_at | DateTime | TIMESTAMP | server_default=now(), onupdate=now() |

## 依赖

- `uuid`（标准库）：主键默认值
- `sqlalchemy.String, DateTime, func`：列类型和函数
- `sqlalchemy.orm.Mapped, mapped_column`：类型化 ORM 映射
- `src.infrastructure.persistence.database.Base`：声明式基类

## 注意事项

- 此为纯数据模型，不包含领域逻辑——领域实体和持久化模型通过 `_to_entity()` 双向转换
- `id` 默认值在 Python 层生成（`uuid.uuid4()`），而非数据库层生成
- 表创建通过 `Base.metadata.create_all` 自动执行（在 main.py on_startup 中）
