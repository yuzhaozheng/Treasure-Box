# Deployment

部署资产按环境与组件拆分：

- `docker/backend/Dockerfile`
- `docker/frontend/Dockerfile`
- `docker/runtime/Dockerfile`
- `docker-compose.yml`
- `k8s/`
- `envs/<env>/`

当前 compose 是开发骨架，生产部署需要加入租户 PVC、密钥注入、egress 策略和 runtime operator。