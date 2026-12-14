FROM node:24-bookworm-slim

WORKDIR /app
RUN corepack enable
COPY frontend /app/frontend
RUN pnpm --dir frontend install --frozen-lockfile
RUN pnpm --dir frontend build
EXPOSE 3000

CMD ["pnpm", "--dir", "frontend", "--filter", "@treasure-box/web", "start"]