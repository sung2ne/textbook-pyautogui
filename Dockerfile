FROM python:3.11-slim

RUN apt-get update && apt-get install -y \
    xvfb \
    python3-tk \
    libx11-dev \
    scrot \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# 가상 디스플레이를 먼저 띄우고 스크립트 실행
CMD ["sh", "-c", "Xvfb :99 -screen 0 1920x1080x24 & DISPLAY=:99 python main.py"]
