# Script de instalacion para el Bot Asistente de Viajes
# Ejecutar con: .\setup.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Bot Asistente de Viajes - Instalacion" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar Python
Write-Host "Verificando instalacion de Python..." -ForegroundColor Yellow
try {
    $pythonVersion = py --version
    Write-Host "OK Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "X Python no encontrado. Por favor instala Python 3.7 o superior" -ForegroundColor Red
    exit 1
}

# Crear entorno virtual
Write-Host ""
if (Test-Path "venv") {
    Write-Host "Entorno virtual ya existe. Usando el existente..." -ForegroundColor Yellow
} else {
    Write-Host "Creando entorno virtual..." -ForegroundColor Yellow
    py -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "OK Entorno virtual creado" -ForegroundColor Green
    } else {
        Write-Host "X Error al crear entorno virtual" -ForegroundColor Red
        exit 1
    }
}

# Activar entorno virtual
Write-Host "Activando entorno virtual..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "OK Entorno virtual activado" -ForegroundColor Green

# Instalar dependencias
Write-Host ""
Write-Host "Instalando dependencias..." -ForegroundColor Yellow
& ".\venv\Scripts\pip.exe" install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "OK Dependencias instaladas correctamente" -ForegroundColor Green
} else {
    Write-Host "X Error al instalar dependencias" -ForegroundColor Red
    exit 1
}

# Descargar modelo de spaCy
Write-Host ""
Write-Host "Descargando modelo de spaCy para espanol..." -ForegroundColor Yellow
& ".\venv\Scripts\python.exe" -m spacy download es_core_news_sm

if ($LASTEXITCODE -eq 0) {
    Write-Host "OK Modelo de spaCy descargado correctamente" -ForegroundColor Green
} else {
    Write-Host "X Error al descargar el modelo de spaCy" -ForegroundColor Red
    exit 1
}

# Resultado final
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Instalacion completada exitosamente!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "IMPORTANTE: Para usar el bot, primero activa el entorno virtual:" -ForegroundColor Yellow
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host ""
Write-Host "O usa el script de activacion:" -ForegroundColor Yellow
Write-Host "  .\activar.ps1" -ForegroundColor White
Write-Host ""
Write-Host "Luego ejecuta el bot:" -ForegroundColor Yellow
Write-Host "  python bot_asistente_viajes.py" -ForegroundColor White
Write-Host ""
Write-Host "Para ejecutar las pruebas:" -ForegroundColor Yellow
Write-Host "  python test_bot.py" -ForegroundColor White
Write-Host ""

$ejecutarPrueba = Read-Host "Deseas ejecutar una prueba ahora? (s/n)"
if ($ejecutarPrueba -eq "s") {
    Write-Host ""
    & ".\venv\Scripts\python.exe" test_bot.py
}
