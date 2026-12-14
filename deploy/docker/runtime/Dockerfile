FROM node:24-bookworm-slim

WORKDIR /opt/dsh-agent
RUN corepack enable
COPY dsh-agent /opt/dsh-agent
RUN pnpm install --frozen-lockfile
RUN pnpm run build

CMD ["pnpm", "dsh", "--profile", "sdk"]