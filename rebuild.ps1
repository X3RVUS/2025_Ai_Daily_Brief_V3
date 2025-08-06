# rebuild.ps1
# -----------------------------
# Stoppt Container, bereinigt alte Images
# und baut die Docker-Umgebung neu auf.
# -----------------------------

Write-Host "Stoppe laufende Container..." -ForegroundColor Cyan
docker-compose down

Write-Host "Entferne nicht mehr verwendete Images..." -ForegroundColor Cyan
docker image prune -f

Write-Host "Baue Docker-Umgebung neu auf..." -ForegroundColor Cyan
docker-compose build --no-cache

Write-Host "Starte Umgebung..." -ForegroundColor Cyan
docker-compose up -d

Write-Host "Docker-Umgebung wurde erfolgreich neu aufgebaut." -ForegroundColor Green
Write-Host "Frontend erreichbar unter: http://localhost:8080"
Write-Host "Backend erreichbar unter: http://localhost:5000"
