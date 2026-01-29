# Script de activación del entorno virtual
# Ejecutar con: .\activar.ps1

Write-Host "Activando entorno virtual..." -ForegroundColor Cyan

if (Test-Path "venv\Scripts\Activate.ps1") {
    & ".\venv\Scripts\Activate.ps1"
    Write-Host "✓ Entorno virtual activado" -ForegroundColor Green
    Write-Host ""
    Write-Host "Ahora puedes ejecutar:" -ForegroundColor Yellow
    Write-Host "  python bot_asistente_viajes.py" -ForegroundColor White
    Write-Host "  python test_bot.py" -ForegroundColor White
    Write-Host "  python ejemplos.py" -ForegroundColor White
} else {
    Write-Host "✗ No se encontró el entorno virtual" -ForegroundColor Red
    Write-Host "Ejecuta primero: .\setup.ps1" -ForegroundColor Yellow
}
