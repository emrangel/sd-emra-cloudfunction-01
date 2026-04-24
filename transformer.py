import json
import pandas as pd

def run_transformation(storage_client, bucket_name, date_str):
    """Busca los JSON del día, los procesa y guarda un CSV consolidado."""
    bucket = storage_client.get_bucket(bucket_name)
    prefix_source = f'ingested/json/web_users/{date_str}'
    prefix_target = f'transformed/csv/web_users/{date_str}'
    
    blobs = bucket.list_blobs(prefix=prefix_source)
    rows = []

    for blob in blobs:
        # Descarga el contenido del JSON
        json_data = json.loads(blob.download_as_text())
        df = pd.DataFrame(json_data)

        # Mapeo de columnas según la lógica del notebook
        for _, row in df.iterrows():
            rows.append({
                'id': row['id'].get('value'),
                'first_name': row['name'].get('first'),
                'last_name': row['name'].get('last'),
                'username': row['login'].get('username'),
                'email': row['email'],
                'phone_number': row['cell'],
                'date_of_birth': row['dob'].get('date'),
                'employment_title': row['name'].get('title'),
                'address_street': f"{row['location']['street']['name']} {row['location']['street']['number']}",
                'address_city': row['location'].get('city'),
                'address_state': row['location'].get('state'),
                'address_country': row['location'].get('country')
            })

    if rows:
        df_silver = pd.DataFrame(rows)
        target_path = f'gs://{bucket_name}/{prefix_target}/web_users.csv'
        # pandas gestiona la creación del prefijo en el destino automáticamente
        df_silver.to_csv(target_path, index=False)
        print(f"Transformación exitosa: {target_path}")
    else:
        print("No se encontraron datos para transformar.")