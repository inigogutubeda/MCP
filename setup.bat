@echo off
echo ========================================
echo Instalador - Demo MCP Finanzas
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no está instalado o no está en el PATH
    echo.
    echo Por favor:
    echo 1. Descarga Python de https://www.python.org/downloads/
    echo 2. Durante la instalacion, marca "Add Python to PATH"
    echo 3. Ejecuta este script nuevamente
    echo.
    pause
    exit /b 1
)

echo [OK] Python encontrado
python --version
echo.

REM Verificar si pip está disponible
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip no está disponible
    echo Por favor, reinstala Python con pip incluido
    pause
    exit /b 1
)

echo [OK] pip encontrado
echo.

REM Instalar dependencias
echo Instalando dependencias...
echo.
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERROR] No se pudieron instalar las dependencias
    echo Verifica tu conexion a internet e intenta nuevamente
    pause
    exit /b 1
)

echo.
echo ========================================
echo Instalacion completada exitosamente!
echo ========================================
echo.
echo Para ejecutar la demo, usa:
echo   python demo_client.py
echo.
pause
