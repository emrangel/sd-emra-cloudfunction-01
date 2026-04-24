import functions_framework
from google.cloud import storage
from ingestor import run_ingestion
from transformer import run_transformation

# Configuraciones fijas
PROJECT_ID = 'project-d0c76d9f-d27a-4298-8e3'
BUCKET_NAME = 'sd-consola-bucket-emra'

@functions_framework.cloud_event
def subscribe_trigger(cloud_event):
    """Punto de entrada de la Cloud Function."""
    
    # El cliente se crea una vez y se pasa a los módulos
    storage_client = storage.Client(project=PROJECT_ID)
    
    try:
        # 1. Ejecutar Ingesta
        print("--- Iniciando Ingesta ---")
        date_folder = run_ingestion(storage_client, BUCKET_NAME)
        
        # 2. Ejecutar Transformación
        print("--- Iniciando Transformación ---")
        run_transformation(storage_client, BUCKET_NAME, date_folder)
        
        return "Pipeline completado con éxito", 200
        
    except Exception as e:
        print(f"Error en el pipeline: {str(e)}")
        return f"Error: {str(e)}", 500