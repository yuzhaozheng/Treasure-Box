# Frontend

产品前端只与 `backend` 的 REST / SSE / WebSocket 交互，不直连 DSH。

```powershell
pnpm install
pnpm dev
```

- `apps/web`：用户产品。
- `apps/admin`：运营管理台。
- `packages/api-client`：由 OpenAPI 生成的客户端预留包。
- `packages/agent-events`：`contracts/events.schema.json` 对应的 TypeScript 类型与解析入口。