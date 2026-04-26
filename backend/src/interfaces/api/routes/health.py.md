# health.py

## 概述

健康检查路由模块，提供服务可用性的探活端点，用于负载均衡器、容器编排和监控系统的健康检查。

## 实现功能

- 健康检查：`GET /api/health` 返回服务状态

## 输入

无请求参数。

## 输出

| 状态码 | 响应体 |
|--------|--------|
| 200 | `{"status": "ok"}` |

## 依赖

- `fastapi.APIRouter`

## 注意事项

- 当前仅返回静态状态，不检查数据库/MinIO 连通性——如果需要深度健康检查可增加 DB ping 和 MinIO list_buckets 验证
- 路由注册在 `main.py` 中通过 `app.include_router(health.router)` 完成（无前缀）
