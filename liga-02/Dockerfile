FROM python:3.14-slim

LABEL org.opencontainers.image.title="liga-02" \
      org.opencontainers.image.description="Gestor de temporada de la liga de videojuegos (LIGA-02 Halcones del Levante)" \
      org.opencontainers.image.version="1.0.0" \
      org.opencontainers.image.authors="Iker Alcolea Mateos, David Raúl Rus Almaján"

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python -m pytest -q

CMD ["python", "main.py"]
