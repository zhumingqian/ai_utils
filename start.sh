#!/usr/bin/env sh
set -eu

mkdir -p /app/logs
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
