@echo off
echo ==== GERANDO EXECUTAVEL PUBLICAAUTO ====
if not exist imagens (
    echo [ERRO] Pasta "imagens" nao encontrada.
    pause
    exit /b
)
if not exist database.db (
    echo Criando arquivo database.db vazio...
    type nul > database.db
)
pyinstaller --onefile --noconsole --name "PublicaAuto" --add-data "imagens;imagens" --add-data "database.db;." app.py
pause
echo ==== EXECUTAVEL GERADO COM SUCESSO! ====