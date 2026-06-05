from minio import Minio
from dotenv import load_dotenv
import os
import sqlite3
from datetime import timedelta

load_dotenv()

MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT")
ACCESS_KEY = os.getenv("ACCESS_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

cliente = Minio(
    endpoint=MINIO_ENDPOINT,
    access_key=ACCESS_KEY,
    secret_key=SECRET_KEY,
    secure=False
)

# banco de dados
conn = sqlite3.connect("contratos.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS arquivos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        bucket_name TEXT NOT NULL,
        object_name TEXT NOT NULL
    )
""")
conn.commit()


# criar bucket
bucket_name = "contratos"

if not cliente.bucket_exists(bucket_name):
   cliente.make_bucket(bucket_name)
   print(cliente.list_buckets())


# fazer upload e salvar no banco
def fazer_upload(bucket_name, object_name, file_path):
    cliente.fput_object(
        bucket_name=bucket_name,
        object_name=object_name,
        file_path=file_path,
    )
    cursor.execute(
        "INSERT INTO arquivos (bucket_name, object_name) VALUES (?, ?)",
        (bucket_name, object_name),
    )
    conn.commit()
    print(file_path, "uploaded como", object_name, "no bucket", bucket_name)
    return cursor.lastrowid


# gera URL para visualizar no navegador (sem forçar download)
def gerar_url_visualizacao(arquivo_id):
    row = cursor.execute(
        "SELECT bucket_name, object_name FROM arquivos WHERE id = ?",
        (arquivo_id,),
    ).fetchone()

    if not row:
        raise ValueError(f"Arquivo com id {arquivo_id} não encontrado")

    bucket_name, object_name = row

    url = cliente.presigned_get_object(
        bucket_name=bucket_name,
        object_name=object_name,
        expires=timedelta(hours=1),
        # carregar o arquivo no navegador, sem forçar download
        response_headers={
            "response-content-disposition": "inline",
            "response-content-type": "application/pdf",
        },
    )
    return url


arquivo_id = fazer_upload(bucket_name, "2025/contrato1.pdf", "doc.pdf")
url = gerar_url_visualizacao(arquivo_id)
print("URL de visualização:", url)
