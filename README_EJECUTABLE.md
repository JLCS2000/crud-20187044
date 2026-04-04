# Generación de Ejecutable - IAHeadHunter

Este documento explica cómo generar un ejecutable de la aplicación IAHeadHunter.

## Requisitos Previos

1. **Python 3.8 o superior** instalado en tu sistema
2. **pip** (gestor de paquetes de Python)
3. **Acceso a internet** para descargar dependencias

## Métodos de Generación

### Método 1: Script Automático (Recomendado)

1. **Ejecuta el archivo batch:**

   ```
   build.bat
   ```

   Este script automáticamente:

   - Instala todas las dependencias
   - Genera el ejecutable
   - Muestra el resultado

### Método 2: Script Python

1. **Ejecuta el script Python:**
   ```
   python build_simple.py
   ```

### Método 3: Manual

1. **Instala las dependencias:**

   ```
   pip install -r requirements.txt
   ```

2. **Genera el ejecutable:**
   ```
   pyinstaller --onefile --name=IAHeadHunter --add-data=public;public --add-data=uploads;uploads --hidden-import=sklearn --hidden-import=pandas --hidden-import=flask --hidden-import=pdfplumber --hidden-import=requests --hidden-import=werkzeug --hidden-import=jinja2 --hidden-import=markupsafe --hidden-import=itsdangerous --hidden-import=click --hidden-import=blinker --clean app.py
   ```

## Resultado

Después de la generación exitosa, encontrarás:

- **Archivo ejecutable:** `dist/IAHeadHunter.exe`
- **Tamaño aproximado:** 50-100 MB (dependiendo de las dependencias)

## Uso del Ejecutable

1. **Ejecuta el archivo:** `IAHeadHunter.exe`
2. **Abre tu navegador** y ve a: `http://localhost:5000`
3. **La aplicación estará funcionando** sin necesidad de Python instalado

## Características del Ejecutable

- ✅ **Autocontenido:** Incluye Python y todas las dependencias
- ✅ **Portable:** Funciona en cualquier Windows sin instalación
- ✅ **Completo:** Incluye interfaz web y funcionalidades de IA
- ✅ **Fácil distribución:** Un solo archivo .exe

## Solución de Problemas

### Error: "No se encuentra pyinstaller"

```
pip install pyinstaller
```

### Error: "Módulo no encontrado"

Asegúrate de que todas las dependencias estén en `requirements.txt`

### Error: "Archivo no encontrado"

Verifica que los archivos `public/` y `uploads/` existan en el directorio

### El ejecutable no inicia

- Ejecuta desde línea de comandos para ver errores
- Verifica que no haya antivirus bloqueando el archivo

## Notas Importantes

- **Primera ejecución:** Puede tardar más tiempo en iniciar
- **Antivirus:** Algunos antivirus pueden detectar falsos positivos
- **Tamaño:** El ejecutable es grande porque incluye Python completo
- **Compatibilidad:** Funciona en Windows 10/11

## Distribución

Para distribuir la aplicación:

1. Copia el archivo `IAHeadHunter.exe` a cualquier carpeta
2. El ejecutable creará automáticamente las carpetas necesarias
3. Los usuarios solo necesitan hacer doble clic para ejecutar

## Soporte

Si tienes problemas:

1. Verifica que Python esté instalado correctamente
2. Ejecuta `pip --version` para confirmar pip funciona
3. Revisa los mensajes de error en la consola
