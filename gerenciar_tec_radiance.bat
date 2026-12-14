@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion
cd /d "%~dp0"
title Gerenciador e Instalador - Tec radiance v1.3.1 (RAG + Genetica Primal + .TEC + Governanca AST)

set "SCRIPT_NAME=tec_radiance.py"
set "APP_NAME=Tec_radiance"

:MENU
cls
echo ============================================================================
echo   Tec radiance v1.3.1 - RAG CIENTIFICO + GENETICA PRIMAL + CONTAINER .TEC
echo   Autor: Leandro Israel Sarnik
echo ============================================================================
if exist "%SCRIPT_NAME%" (
    echo   [OK] Script detectado: %SCRIPT_NAME%
) else (
    echo   [AVISO] Script nao encontrado: %SCRIPT_NAME%
)
if exist "conhecimento.db" (
    echo   [OK] Banco SQLite detectado: conhecimento.db
) else (
    echo   [INFO] conhecimento.db sera criado na primeira execucao.
)
echo.
echo   [1] Executar Tec radiance v1.3.1 (Terminal Interativo)
echo   [2] Iniciar Painel Web + Governanca AST (http://127.0.0.1:8080/governanca)
echo   [3] Criar Estrutura de Pastas do Projeto (compressor_primal, idiomas, etc.)
echo   [4] Verificar Ambiente Python e Bibliotecas Nativas
echo   [5] Executar Autoteste das Torres Primais (--test-torres)
echo   [6] Instalar / Atualizar PyInstaller (para gerar .exe)
echo   [7] Compilar Executavel Windows (.exe) via PyInstaller (--onedir --noupx)
echo   [8] Backup Completo (SQLite + Livros .TEC + Idiomas + Diario + Script)
echo   [9] Abrir Pasta do Projeto
echo   [0] Sair
echo ============================================================================
set /p "OPCAO=Escolha uma opcao: "

if "%OPCAO%"=="1" goto EXECUTAR
if "%OPCAO%"=="2" goto EXECUTAR_API
if "%OPCAO%"=="3" goto ESTRUTURA
if "%OPCAO%"=="4" goto VERIFICAR
if "%OPCAO%"=="5" goto TEST_TORRES
if "%OPCAO%"=="6" goto INSTALAR_PYINSTALLER
if "%OPCAO%"=="7" goto COMPILAR
if "%OPCAO%"=="8" goto BACKUP
if "%OPCAO%"=="9" goto ABRIR_PASTA
if "%OPCAO%"=="0" goto SAIR

echo [AVISO] Opcao invalida.
timeout /t 2 >nul
goto MENU

:EXECUTAR
cls
echo Iniciando %SCRIPT_NAME%...
echo.
if not exist "%SCRIPT_NAME%" (
    echo [ERRO] Arquivo "%SCRIPT_NAME%" nao encontrado nesta pasta!
    pause
    goto MENU
)
python "%SCRIPT_NAME%"
echo.
pause
goto MENU

:EXECUTAR_API
cls
echo Iniciando Painel Web + API REST do %SCRIPT_NAME%...
echo Painel principal:  http://127.0.0.1:8080
echo Painel Governanca: http://127.0.0.1:8080/governanca
echo Pressione Ctrl+C para encerrar o servidor e voltar ao menu.
echo.
if not exist "%SCRIPT_NAME%" (
    echo [ERRO] Arquivo "%SCRIPT_NAME%" nao encontrado nesta pasta!
    pause
    goto MENU
)
python "%SCRIPT_NAME%" --api
echo.
pause
goto MENU

:ESTRUTURA
cls
echo ============================================================================
echo   INICIALIZANDO ESTRUTURA DE DIRETORIOS - Tec radiance v1.3.1
echo ============================================================================
mkdir "compressor_primal" 2>nul
mkdir "compressor_primal\livros" 2>nul
mkdir "backups_radiante" 2>nul
mkdir "registro_experimental" 2>nul
mkdir "idiomas" 2>nul
mkdir "plugins_ia\pendentes" 2>nul
mkdir "plugins_ia\ativos" 2>nul
mkdir "plugins_ia\quarentena_bloqueados" 2>nul
echo [OK] Estrutura pronta para uso!
pause
goto MENU

:VERIFICAR
cls
echo ============================================================================
echo   DIAGNOSTICO DE AMBIENTE PYTHON - Tec radiance v1.3.1
echo ============================================================================
python --version 2>nul
if errorlevel 1 (
    echo [ERRO] Python nao encontrado no PATH do Windows!
    pause
    goto MENU
)
echo [OK] Python detectado.
echo.
python -c "import sqlite3, multiprocessing, http.server, ast, hashlib, urllib.request, zlib, lzma, struct, difflib, argparse, json, math, importlib.util; print('[OK] Todos os modulos nativos estao prontos!')"
echo.
python -m PyInstaller --version 2>nul
if errorlevel 1 (
    echo [INFO] PyInstaller nao instalado. Use a opcao [6] se desejar gerar um .exe.
) else (
    echo [OK] PyInstaller pronto para compilacao.
)
echo.
pause
goto MENU

:TEST_TORRES
cls
echo ============================================================================
echo   AUTOTESTE - TORRES DE POTENCIACAO PRIMAL
echo ============================================================================
if not exist "%SCRIPT_NAME%" (
    echo [ERRO] Arquivo "%SCRIPT_NAME%" nao encontrado nesta pasta!
    pause
    goto MENU
)
python "%SCRIPT_NAME%" --test-torres
echo.
pause
goto MENU

:INSTALAR_PYINSTALLER
cls
python -m pip install --upgrade pip
python -m pip install --upgrade pyinstaller
echo.
pause
goto MENU

:COMPILAR
cls
echo ============================================================================
echo   COMPILANDO EXECUTAVEL STANDALONE (%APP_NAME%.exe)
echo ============================================================================
if not exist "%SCRIPT_NAME%" (
    echo [ERRO] Arquivo "%SCRIPT_NAME%" nao encontrado nesta pasta!
    pause
    goto MENU
)
python -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo [AVISO] PyInstaller nao encontrado. Instalando automaticamente...
    python -m pip install pyinstaller
)
python -m PyInstaller --noconfirm --clean --onedir --noupx --console --name "%APP_NAME%" "%SCRIPT_NAME%"
if errorlevel 1 (
    echo [ERRO] Falha durante a compilacao.
) else (
    echo [SUCESSO] Executavel gerado em: dist\%APP_NAME%\%APP_NAME%.exe
)
echo.
pause
goto MENU

:BACKUP
cls
echo ============================================================================
echo   BACKUP COMPLETO - Tec radiance v1.3.1
echo ============================================================================
for /f "usebackq delims=" %%I in (`powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss"`) do set "STAMP=%%I"
if not defined STAMP set "STAMP=manual"
set "BKP_DIR=backups_manual\backup_%STAMP%"
mkdir "%BKP_DIR%" 2>nul

set "COPIADOS=0"
if exist "conhecimento.db" (
    copy "conhecimento.db" "%BKP_DIR%\" >nul
    set /a COPIADOS+=1
)
if exist "tecelao_conhecimento.db" (
    copy "tecelao_conhecimento.db" "%BKP_DIR%\" >nul
    set /a COPIADOS+=1
)
if exist "cache_conhecimento.json" (
    copy "cache_conhecimento.json" "%BKP_DIR%\" >nul
    set /a COPIADOS+=1
)
if exist "registro_experimental\diario_de_evolucao.md" (
    copy "registro_experimental\diario_de_evolucao.md" "%BKP_DIR%\" >nul
    set /a COPIADOS+=1
)
if exist "compressor_primal\livros" (
    xcopy "compressor_primal\livros" "%BKP_DIR%\livros\" /E /I /Q /Y >nul
    set /a COPIADOS+=1
)
if exist "idiomas" (
    xcopy "idiomas" "%BKP_DIR%\idiomas\" /E /I /Q /Y >nul
    set /a COPIADOS+=1
)
if exist "%SCRIPT_NAME%" (
    copy "%SCRIPT_NAME%" "%BKP_DIR%\" >nul
    set /a COPIADOS+=1
)
echo [SUCESSO] %COPIADOS% item(ns) salvos em: %BKP_DIR%
echo.
pause
goto MENU

:ABRIR_PASTA
start "" "%CD%"
goto MENU

:SAIR
endlocal
exit /b 0
