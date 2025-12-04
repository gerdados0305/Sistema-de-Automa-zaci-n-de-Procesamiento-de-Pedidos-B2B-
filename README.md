# Sistema de Automatización de Procesamiento de Pedidos

Este proyecto es una aplicación de consola en Python diseñada para automatizar la ingesta, validación y estandarización de pedidos B2B provenientes de múltiples formatos (CSV, JSON).

## 📋 Requisitos Previos

* Python 3.8 o superior.
* No requiere bases de datos externas.

## 🚀 Instrucciones de Instalación y Ejecución

1.  **Clonar el repositorio o descargar el código.**
2.  **Instalar dependencias:**
    Ejecuta el siguiente comando en la terminal para instalar las librerías necesarias (pytest):
    ```bash
    pip install -r requirements.txt
    ```
3.  **Preparar los archivos de entrada:**
    Coloca tus archivos `.csv` o `.json` en la carpeta `input/`.
    *(Se incluyen archivos de ejemplo en esta carpeta)*.
4.  **Ejecutar la aplicación:**
    ```bash
    python main.py
    ```
5.  **Verificar resultados:**
    * Los pedidos procesados correctamente aparecerán como JSON en la carpeta `output/`.
    * Los pedidos con errores serán movidos a la carpeta `rejected/` junto con un reporte `.txt` del error.

## 🧪 Ejecución de Tests

El proyecto utiliza `unittest` para validar la lógica de negocio y asegurar la calidad del código. Para correr las pruebas:

```bash
python -m unittest discover tests