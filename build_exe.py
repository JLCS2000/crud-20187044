import PyInstaller.__main__
import os
import sys

def build_executable():
    """Construye el ejecutable de la aplicación Flask"""
    
    # Configuración de PyInstaller
    PyInstaller.__main__.run([
        'app.py',  # Archivo principal
        '--onefile',  # Crear un solo archivo ejecutable
        '--windowed',  # No mostrar consola (opcional, quitar si quieres ver logs)
        '--name=IAHeadHunter',  # Nombre del ejecutable
        '--add-data=public;public',  # Incluir carpeta public
        '--add-data=uploads;uploads',  # Incluir carpeta uploads
        '--hidden-import=sklearn.neighbors.typedefs',
        '--hidden-import=sklearn.neighbors.quad_tree',
        '--hidden-import=sklearn.tree._utils',
        '--hidden-import=sklearn.utils._cython_blas',
        '--hidden-import=sklearn.neighbors._partition_nodes',
        '--hidden-import=sklearn.tree._splitter',
        '--hidden-import=sklearn.utils._typedefs',
        '--hidden-import=sklearn.utils._weight_vector',
        '--hidden-import=sklearn.utils._fast_dict',
        '--hidden-import=sklearn.utils._heap',
        '--hidden-import=sklearn.utils._sorting',
        '--hidden-import=sklearn.utils._cython_blas',
        '--hidden-import=sklearn.utils._typedefs',
        '--hidden-import=sklearn.utils._weight_vector',
        '--hidden-import=sklearn.utils._fast_dict',
        '--hidden-import=sklearn.utils._heap',
        '--hidden-import=sklearn.utils._sorting',
        '--hidden-import=pdfplumber',
        '--hidden-import=pandas',
        '--hidden-import=flask',
        '--hidden-import=werkzeug',
        '--hidden-import=jinja2',
        '--hidden-import=markupsafe',
        '--hidden-import=itsdangerous',
        '--hidden-import=click',
        '--hidden-import=blinker',
        '--hidden-import=requests',
        '--icon=icon.ico',  # Opcional: agregar icono si tienes uno
        '--clean',  # Limpiar archivos temporales
        '--distpath=dist',  # Carpeta de salida
        '--workpath=build',  # Carpeta de trabajo
    ])

if __name__ == '__main__':
    build_executable()
    print("¡Ejecutable generado exitosamente!")
    print("El archivo se encuentra en la carpeta 'dist'") 