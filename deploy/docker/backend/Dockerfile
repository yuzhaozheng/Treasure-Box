FROM python:3.12-slim

WORKDIR /app
COPY backend /app/backend
RUN python -m pip install --no-cache-dir /app/backend

ENV DSH_HOME=/var/lib/treasure-box/dsh-home
ENV DSH_WORKSPACE=/var/lib/treasure-box/workspace
EXPOSE 8000

CMD ["treasure-box-api"]