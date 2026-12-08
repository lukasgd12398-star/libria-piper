FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 PORT=10000
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends espeak-ng libgomp1 \
    && rm -rf /var/lib/apt/lists/*

RUN python -m pip install --no-cache-dir "piper-tts[http]==1.9.0" requests

RUN python -m piper_tts.download_voices --data-dir /app fr_FR-siwis-medium

COPY app.py /app/app.py

EXPOSE 10000
CMD ["python", "/app/app.py"]
