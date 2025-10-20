@echo off
set PYTHON_PATH=C:\Users\zerni\AppData\Local\Programs\Python\Python313\python.exe

if not exist "%PYTHON_PATH%" (
    echo Erreur: Python n'est pas installé au chemin spécifié: %PYTHON_PATH%
    echo Veuillez installer Python 3.13 ou modifier le chemin dans ce fichier .bat
    pause
    exit /b 1
)

if not exist "input\sample.txt" (
    echo Erreur: Le fichier input/sample.txt est introuvable
    pause
    exit /b 1
)

echo Exécution du WordCount MapReduce...
echo.

"%PYTHON_PATH%" run_local.py input/sample.txt output/result.txt

echo.
echo Terminé! Vérifiez le fichier output/result.txt pour les résultats.
pause
