# 产品架构

## 分层

```text
Frontend
   │ REST / SSE / WebSocket
   ▼
Backend control plane (Python)
   │ AgentRuntime protocol
   ▼
DSH SDK + JSON-RPC
   │
   ▼
dsh-agent (Agent data plane)
   ├── DSH runtime
   ├── our-profiles
   ├── our-bundles
   └── MCP servers
```

## 三段职责

| 段 | 拥有 | 不拥有 |
| --- | --- | --- |
| `dsh-agent` | Agent Loop、工具、沙箱、Profile、Cordis 插件 | 租户、计费、产品 UI |
| `backend` | 认证、租户、会话编排、审批桥、计费、调度、存储 | DSH 内部包、业务工具实现 |
| `frontend` | 用户产品、管理台、流式渲染 | 任何直接 DSH 访问 |

## 关键决策

- 默认按租户隔离 `DSH_HOME` 与 workspace。
- `AgentRuntime` 是控制面与运行时之间的唯一接口。
- 事件先规整为 `contracts/events.schema.json`，再落库和广播。
- 审批请求由控制面接管，默认 fail-closed。
- 长任务进入队列，不在 HTTP 请求内同步等待。
- 定时任务由控制面调度，不使用 DSH host-level schedule。
- 业务能力通过 MCP 扩展，Agent 行为通过 Profile Patch / Cordis 插件扩展。
- 只有 L1 和 L2 都无法满足时才修改 DSH 源码。

## 当前阶段

当前提交提供可运行的三段式骨架和 `AgentRuntime` 接缝。流式事件规整、审批桥、多租户持久化、计费和沙箱调度将在后续里程碑实现。