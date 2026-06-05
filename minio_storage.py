from minio import Minio
from dotenv import load_dotenv
import os
import tempfile
from datetime import timedelta
from interfaces import StorageInterface
from typing import IO

load_dotenv()


class MinioStorage(StorageInterface):
    def __init__(self):
        self._cliente = Minio(
            endpoint=os.getenv("MINIO_ENDPOINT"),
            access_key=os.getenv("ACCESS_KEY"),
            secret_key=os.getenv("SECRET_KEY"),
            secure=False,
        )

    def garantir_bucket(self, bucket_name: str) -> None:
        if not self._cliente.bucket_exists(bucket_name):
            self._cliente.make_bucket(bucket_name)

    def upload(self, bucket_name: str, object_name: str, file: IO, content_type: str) -> None:
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(file.read())
            tmp_path = tmp.name

        self._cliente.fput_object(
            bucket_name=bucket_name,
            object_name=object_name,
            file_path=tmp_path,
            content_type=content_type,
        )
        os.remove(tmp_path)

    def deletar(self, bucket_name: str, object_name: str) -> None:
        self._cliente.remove_object(
            bucket_name=bucket_name,
            object_name=object_name,
        )

    def gerar_url_visualizacao(self, bucket_name: str, object_name: str) -> str:
        return self._cliente.presigned_get_object(
            bucket_name=bucket_name,
            object_name=object_name,
            expires=timedelta(hours=1),
            response_headers={
                "response-content-disposition": "inline",
                "response-content-type": "application/pdf",
            },
        )
