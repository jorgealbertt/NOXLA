@echo off
echo Actualizando inventario desde Stellar...
cd /d "C:\Program Files (x86)\Stellar\isBUSINESS"
python exportar_inventario.py
echo.
echo Proceso finalizado con exito!
pause