FROM python:3.11.9@sha256:7a2c5c9c2d8a0c6c4c1a7a9f3b5e8d1c2f9a6d0b1c3d4e5f67890abcd123456

WORKDIR /app

RUN pip install --no-cache-dir pytest

COPY solution/ /app/solution/
COPY tests/ /tests/
COPY instruction.md /app/instruction.md
COPY task.toml /app/task.toml