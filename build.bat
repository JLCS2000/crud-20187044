@echo off
echo ========================================
echo    CONSTRUYENDO EJECUTABLE IAHeadHunter
echo ========================================
echo.

echo Instalando dependencias...
pip install -r requirements.txt

echo.
echo Generando ejecutable...
python build_exe.py

echo.
echo ========================================
echo ¡PROCESO COMPLETADO!
echo El ejecutable se encuentra en: dist\IAHeadHunter.exe
echo ========================================
pause 