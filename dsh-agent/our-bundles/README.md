# 产品 Cordis 插件

自写插件保持为独立 pnpm workspace 包，不散落到上游 `packages/`。

- `dsh-platform/`：用量上报、审批策略、工具白名单。
- `dsh-tenant-tools/`：租户级工具扩展。

插件包必须声明 `engines.dsh` 或相应的 `@deepseek-ai/dsh*` peer 依赖。