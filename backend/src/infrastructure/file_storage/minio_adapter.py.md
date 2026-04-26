# minio_adapter.py

## 概述

MinIO 对象存储适配器模块，封装文件的上传、下载、删除和 URL 生成操作。作为基础设施层的文件存储适配器。

## 实现功能

- 客户端初始化：从 settings 读取 endpoint、access_key、secret_key、bucket 配置
- 存储桶管理：`ensure_bucket()` 自动检查并创建存储桶
- 文件上传：将 bytes 数据上传到指定 object_name
- 文件下载：从 MinIO 下载对象并返回 bytes
- 文件删除：删除指定对象（不存在时静默跳过）
- 预签名/直连 URL：`get_url()` 返回对象的 HTTP 直连地址

## 输入

| 方法 | 参数 | 类型 | 说明 |
|------|------|------|------|
| upload | object_name | str | MinIO 对象路径（key） |
| upload | data | bytes | 文件二进制内容 |
| upload | content_type | str | MIME 类型 |
| download | object_name | str | 对象路径 |
| delete | object_name | str | 对象路径 |
| get_url | object_name | str | 对象路径 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| upload | str | 对象的 object_name |
| download | bytes | 文件二进制内容 |
| delete | None | 无返回值 |
| get_url | str | HTTP 直连地址 |

## 依赖

- `minio.Minio`：MinIO Python SDK
- `src.config.settings`：MinIO 连接配置

## 注意事项

- MinIO client 当前为同步客户端，upload/download/delete 等操作均为同步调用但在 async 方法中执行（会阻塞事件循环）——生产环境应换用异步 S3 客户端（如 aiobotocore）
- `ensure_bucket()` 在每次 upload 时调用，添加了额外的 bucket_exists API 调用开销
- `get_url` 返回 HTTP（非 HTTPS）直连地址，适合开发环境
- `download` 在对象不存在时抛出 `FileNotFoundError`，`delete` 则静默忽略 S3Error
