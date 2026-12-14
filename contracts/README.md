# 跨段契约

此目录是 `backend`、`frontend` 和 `dsh-agent` 之间的只读共享契约。

- `events.schema.json`：产品统一 Agent 事件协议。
- `openapi.json`：由 `backend/scripts/export_openapi.py` 生成。

修改流程：

1. 修改 `backend` 的事件模型或 API。
2. 重新生成 `openapi.json`。
3. 同步更新 `events.schema.json`。
4. 运行后端测试、前端类型检查与 DSH 升级检查。
5. 三段同时上线。