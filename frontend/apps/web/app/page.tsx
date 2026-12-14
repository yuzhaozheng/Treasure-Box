export default function HomePage() {
  return (
    <main className="shell">
      <p className="eyebrow">Treasure-Box</p>
      <h1>Agent 产品正在搭建中</h1>
      <p className="lede">
        前端通过后端 REST、SSE 和 WebSocket 接口访问智能体能力，不直接连接 DeepSeek Harness。
      </p>
      <section className="panel">
        <h2>当前已就绪</h2>
        <ul>
          <li>DSH 源码底座与固定版本</li>
          <li>Python AgentRuntime 接缝</li>
          <li>统一事件契约</li>
          <li>后端健康检查与会话创建接口</li>
        </ul>
      </section>
    </main>
  );
}