FROM mcr.microsoft.com/devcontainers/base:noble

RUN apt-get update && apt-get install -y \
    clamav \
    exiftool \
    gcc \
    gettext \
    gnupg1 \
    graphviz \
    libcairo2 \
    libffi-dev \
    libfuse2 \
    libjpeg-dev \
    libldap2-dev \
    libpng-dev \
    libsasl2-dev \
    poppler-utils \
    python3-dev \
    sane-utils \
    tesseract-ocr-deu

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
