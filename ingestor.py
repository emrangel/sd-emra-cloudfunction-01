import json
import uuid
import random
import requests
from datetime import datetime

def run_ingestion(storage_client, bucket_name):
    """Extrae datos de la API y los guarda en GCS como JSON."""
    date_str = datetime.now().strftime('%Y%m%d')
    uuid_4dig = str(uuid.uuid4().hex)[:4]
    
    # Nombre del objeto (el prefijo se crea automáticamente al subirlo)
    blob_path = f'ingested/json/web_users/{date_str}/web_users_{uuid_4dig}.json'

    # Extracción
    size = str(random.randint(3, 10))
    url = f'https://randomuser.me/api/?results={size}'
    response = requests.get(url)
    data = response.json()
    
    # Carga a GCS
    bucket = storage_client.get_bucket(bucket_name)
    blob = bucket.blob(blob_path)
    blob.upload_from_string(json.dumps(data['results']))
    
    print(f"Archivo JSON creado: {blob_path}")
    return date_str