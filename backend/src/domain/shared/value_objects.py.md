# value_objects.py

## 概述

共享值对象模块，定义跨领域通用的 `DocumentId` 值对象。作为 DDD 领域层的共享内核，被所有聚合和实体引用。

## 实现功能

- 文档唯一标识：封装 UUID 字符串作为文档标识符
- 工厂方法：`generate()` 类方法自动生成基于 uuid4 的唯一 ID
- 不可变性：`frozen=True` 确保值对象创建后不可修改

## 输入

### generate 类方法

| 输入项 | 类型 | 说明 |
|--------|------|------|
| 无参数 | — | 自动生成 UUID4 |

### 构造函数

| 参数 | 类型 | 说明 |
|------|------|------|
| value | str | 文档标识符字符串 |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| DocumentId | DocumentId | 不可变的文档 ID 值对象 |
| str() | str | 返回内部 value 字符串 |

## 依赖

- `uuid`（标准库）：UUID4 随机生成
- `dataclasses`（标准库）：`@dataclass(frozen=True)` 实现不可变数据类

## 注意事项

- `frozen=True` 约束下，所有字段在 `__init__` 完成后不可修改
- 也支持直接传入已有字符串构造（如从数据库恢复时）：`DocumentId(value="existing-id")`
- 不参与 ORM 映射——是纯领域对象，与持久化解耦
