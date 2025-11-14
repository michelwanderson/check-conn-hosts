FROM python:3.12-slim

WORKDIR /monitor-check-uv

COPY . /monitor-check-uv

# Instalações necessárias: curl, build deps e netcat
RUN apt-get update && apt-get install -y \
    curl \
    gcc \
    libffi-dev \
    libssl-dev \
    netcat-openbsd \
 && apt-get clean && rm -rf /var/lib/apt/lists/*

# Atualiza o pip e instala as dependências
RUN pip install --upgrade pip \
    && pip install uv && pip install -r requirements.txt

EXPOSE 5000


CMD ["uv", "run", "main.py"]