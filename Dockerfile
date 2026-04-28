FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y \
    gcc \
    python3 \
    python3-pip \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app