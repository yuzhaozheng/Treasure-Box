# 产品架构

## 目标

Treasure-Box 是产品仓库，DSH 是独立的智能体底座。产品控制面使用 Python，DSH 负责模型循环、工具调用、会话和上下文压缩。

## 分层

```text
产品 API / Worker
        ↓
treasure_box.agent_runtime
        ↓
deepseek-harness-sdk
        ↓
DSH Runtime
        ↓
Agent Profile + MCP Tools + Workspace
```

## 目录职责

| 路径 | 职责 |
| --- | --- |
| `agent-base/deepseek-harness` | 官方 DSH 源码子模块，固定版本 |
| `src/treasure_box/api` | 产品 HTTP API |
| `src/treasure_box/agent_runtime` | DSH SDK 适配层 |
| `src/treasure_box/worker` | Agent 执行入口 |
| `profiles` | 产品 Profile 和 Patch |
| `tests` | 产品级测试 |
| `infra` | 部署、队列、数据库和沙箱配置 |

## 产品代码边界

- 产品领域逻辑不进入 DSH 子模块。
- 模型循环、会话、压缩和工具调度交给 DSH。
- Python MCP Server 暴露业务能力。
- 产品 API 只暴露稳定的事件协议，不暴露 DSH 原始事件。
- 生产任务通过队列交给 Worker，不在 HTTP 请求内同步执行。

## 后续扩展

建议按以下顺序增加：

1. 任务和 Run 数据模型
2. Redis 队列
3. SSE / WebSocket 事件流
4. Python MCP 工具
5. 租户、权限、审批和审计
6. 沙箱隔离
7. Agent Profile 版本和评测