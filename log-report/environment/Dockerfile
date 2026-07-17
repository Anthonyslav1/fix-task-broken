FROM docker.io/library/python@sha256:0de818129b26ed8f46fd772f540c80e277b67a28229531a1ba0fdacfaed19bcb

RUN pip install --no-cache-dir pytest==8.4.1

WORKDIR /app

COPY access.log /app/access.log
