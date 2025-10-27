# Script de Setup para Sistema Solicita
# Execute com: .\setup.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Sistema Solicita - Setup Inicial" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se Python está instalado
Write-Host "Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version
    Write-Host "✓ $pythonVersion encontrado" -ForegroundColor Green
} catch {
    Write-Host "✗ Python não encontrado. Instale Python 3.8+ antes de continuar." -ForegroundColor Red
    exit 1
}

# Criar ambiente virtual
Write-Host "`nCriando ambiente virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "✓ Ambiente virtual já existe" -ForegroundColor Green
} else {
    python -m venv venv
    Write-Host "✓ Ambiente virtual criado" -ForegroundColor Green
}

# Ativar ambiente virtual
Write-Host "`nAtivando ambiente virtual..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Instalar dependências
Write-Host "`nInstalando dependências..." -ForegroundColor Yellow
pip install --upgrade pip
pip install -r requirements.txt
Write-Host "✓ Dependências instaladas" -ForegroundColor Green

# Verificar arquivo .env
Write-Host "`nVerificando configuração..." -ForegroundColor Yellow
if (-not (Test-Path ".env")) {
    Write-Host "⚠ Arquivo .env não encontrado" -ForegroundColor Yellow
    if (Test-Path ".env.example") {
        Copy-Item ".env.example" ".env"
        Write-Host "✓ Arquivo .env criado a partir do exemplo" -ForegroundColor Green
        Write-Host "⚠ IMPORTANTE: Edite o arquivo .env com suas configurações!" -ForegroundColor Yellow
        Write-Host "  - Configure as credenciais do PostgreSQL" -ForegroundColor Yellow
        Write-Host "  - Gere uma SECRET_KEY" -ForegroundColor Yellow
    }
} else {
    Write-Host "✓ Arquivo .env encontrado" -ForegroundColor Green
}

# Gerar SECRET_KEY
Write-Host "`nGerando SECRET_KEY..." -ForegroundColor Yellow
$secretKey = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
Write-Host "Sua SECRET_KEY gerada:" -ForegroundColor Cyan
Write-Host $secretKey -ForegroundColor White
Write-Host "Cole esta chave no arquivo .env na linha SECRET_KEY" -ForegroundColor Yellow

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "   Setup concluído!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "`nPróximos passos:" -ForegroundColor Yellow
Write-Host "1. Configure o PostgreSQL (veja INSTALL.md)" -ForegroundColor White
Write-Host "2. Edite o arquivo .env com suas credenciais" -ForegroundColor White
Write-Host "3. Execute: python manage.py migrate" -ForegroundColor White
Write-Host "4. Execute: python manage.py createsuperuser" -ForegroundColor White
Write-Host "5. Execute: python manage.py runserver" -ForegroundColor White
Write-Host "`nConsulte INSTALL.md para instruções detalhadas" -ForegroundColor Cyan
