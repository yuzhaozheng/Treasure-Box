# Agent 底座

`deepseek-harness/` 是官方 DSH 源码子模块，当前固定为：

```text
tag: dsh-v0.2.3-alpha.4
commit: da0d9842537f4ce472691d53ad9467eaa5a0b0a8
```

产品代码不直接修改该目录。需要扩展智能体能力时，优先通过：

1. `deepseek-harness-sdk`
2. Agent Profile / Cordis Patch
3. Python MCP Server
4. 独立 DSH 插件

只有必须修改 Runtime 核心时，才 Fork DSH 仓库，并把子模块 URL 切换到自己的 Fork。