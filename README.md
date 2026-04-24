# Pipeline de Ingesta y Transformación: Web Users

Este proyecto implementa un pipeline de datos automatizado mediante una **Google Cloud Function (2nd Gen)**. El flujo extrae datos de una API externa, los persiste en un Data Lake en Google Cloud Storage (GCS) y realiza una transformación para limpiar y estructurar los datos en formato tabular.

## 🏗️ Arquitectura del Flujo

1.  **Disparador (Trigger):** Un mensaje en un tópico de **Google Pub/Sub** activa la ejecución.
2.  **Ingesta (Capa Bronze):** 
    *   Extrae un número aleatorio de usuarios de la API [randomuser.me](https://randomuser.me/).
    *   Guarda los datos crudos en formato JSON en `gs://{BUCKET}/ingested/json/web_users/{YYYYMMDD}/`.
3.  **Transformación (Capa Silver):** 
    *   Lee los archivos JSON generados en el paso anterior.
    *   Utiliza **Pandas** para aplanar la estructura anidada y seleccionar campos clave.
    *   Exporta un archivo CSV consolidado en `gs://{BUCKET}/transformed/csv/web_users/{YYYYMMDD}/`.

## 📂 Estructura del Proyecto

*   `main.py`: Punto de entrada que orquesta las fases de ingesta y transformación.
*   `ingestor.py`: Lógica de extracción de la API y carga inicial a GCS.
*   `transformer.py`: Lógica de procesamiento de datos y conversión a CSV.
*   `requirements.txt`: Dependencias de Python necesarias.

## 🛠️ Requisitos Previos

*   Proyecto en Google Cloud Platform (GCP).
*   Bucket de Google Cloud Storage creado.
*   SDK de Google Cloud (`gcloud`) configurado.
*   Cuenta de servicio con permisos de:
    *   `Storage Object Admin`
    *   `Pub/Sub Publisher`

## 🚀 Instalación y Configuración Local

1.  **Clonar el repositorio y entrar al directorio:**
    ```bash
    cd sd-emra-cloudfunction-01
    ```

2.  **Crear y activar un entorno virtual:**
    ```bash
    python -m venv .venv
    # En Windows:
    .venv\Scripts\activate
    # En Linux/Mac:
    source .venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

## ☁️ Despliegue en Google Cloud

1.  **Crear el tópico de Pub/Sub (si no existe):**
    ```bash
    gcloud pubsub topics create sd-emra-cloud
    ```

2.  **Desplegar la Cloud Function:**
    Modifica el parámetro `--service-account` con tu cuenta de servicio y ejecuta:

    ```bash
    gcloud functions deploy web-users-pipeline \
      --gen2 \
      --region=us-central1 \
      --runtime=python311 \
      --entry-point=subscribe_trigger \
      --service-account="TU_SERVICE_ACCOUNT@TU_PROYECTO.iam.gserviceaccount.com" \
      --trigger-topic=sd-emra-cloud \
      --source=. \
      --quiet
    ```

## 🧪 Prueba del Pipeline

Para disparar manualmente el pipeline sin esperar a un evento externo, publica un mensaje en el tópico:

```bash
gcloud pubsub topics publish sd-emra-cloud --message="start"
```

Verifica los logs en la consola de Google Cloud o mediante el comando:
```bash
gcloud functions logs read web-users-pipeline --gen2 --region=us-central1
```

---
**Nota:** Asegúrate de actualizar las constantes `PROJECT_ID` y `BUCKET_NAME` en `main.py` antes del despliegue para que coincidan con tu entorno.


git remote add origin git@github-personal:emrangel/sd-emra-cloudfunction-01.git