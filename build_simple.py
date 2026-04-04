import subprocess
import sys
import os

def install_requirements():
    """Instala las dependencias necesarias"""
    print("Instalando dependencias...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def build_executable():
    """Construye el ejecutable usando PyInstaller"""
    print("Generando ejecutable...")
    
    # Comando PyInstaller
    cmd = [
        "pyinstaller",
        "--onefile",
        "--name=IAHeadHunter",
        "--add-data=public;public",
        "--add-data=uploads;uploads",
        "--hidden-import=sklearn",
        "--hidden-import=pandas",
        "--hidden-import=flask",
        "--hidden-import=pdfplumber",
        "--hidden-import=requests",
        "--hidden-import=werkzeug",
        "--hidden-import=jinja2",
        "--hidden-import=markupsafe",
        "--hidden-import=itsdangerous",
        "--hidden-import=click",
        "--hidden-import=blinker",
        "--clean",
        "app.py"
    ]
    
    subprocess.check_call(cmd)
    print("¡Ejecutable generado exitosamente!")
    print("El archivo se encuentra en: dist/IAHeadHunter.exe")

if __name__ == "__main__":
    try:
        install_requirements()
        build_executable()
    except Exception as e:
        print(f"Error: {e}")
        input("Presiona Enter para salir...") 