import os
from interfaces import StorageInterface, ArquivoRepositoryInterface


class ArquivoService:
    def __init__(self, storage: StorageInterface, repository: ArquivoRepositoryInterface):
        self._storage = storage
        self._repository = repository

    def upload(self, bucket_name: str, filename: str, file, content_type: str) -> dict:
        filename = os.path.basename(filename)
        object_name = f"2025/{filename}"

        self._storage.upload(
            bucket_name=bucket_name,
            object_name=object_name,
            file=file,
            content_type=content_type,
        )

        arquivo_id = self._repository.salvar(
            nome=filename,
            bucket_name=bucket_name,
            object_name=object_name,
        )

        return {"id": arquivo_id, "nome": filename}

    def listar(self) -> list[dict]:
        return self._repository.listar()

    def deletar(self, arquivo_id: int) -> None:
        arquivo = self._repository.buscar_por_id(arquivo_id)

        if not arquivo:
            raise ValueError(f"Arquivo {arquivo_id} não encontrado")

        self._storage.deletar(
            bucket_name=arquivo["bucket_name"],
            object_name=arquivo["object_name"],
        )
        self._repository.deletar(arquivo_id)

    def gerar_url_visualizacao(self, arquivo_id: int) -> str:
        arquivo = self._repository.buscar_por_id(arquivo_id)

        if not arquivo:
            raise ValueError(f"Arquivo {arquivo_id} não encontrado")

        return self._storage.gerar_url_visualizacao(
            bucket_name=arquivo["bucket_name"],
            object_name=arquivo["object_name"],
        )
