# ---------------------------------------------------
# Stage 1: Base Image mit Python
# ---------------------------------------------------
FROM python:3.12-slim

# Setze Arbeitsverzeichnis
WORKDIR /app

# Abhängigkeiten installieren
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Quellcode kopieren
COPY backend/ .

# Flask starten
CMD ["python", "app.py"]
