from abc import ABC, abstractmethod
from typing import IO


class StorageInterface(ABC):
    @abstractmethod
    def garantir_bucket(self, bucket_name: str) -> None: ...

    @abstractmethod
    def upload(self, bucket_name: str, object_name: str, file: IO, content_type: str) -> None: ...

    @abstractmethod
    def deletar(self, bucket_name: str, object_name: str) -> None: ...

    @abstractmethod
    def gerar_url_visualizacao(self, bucket_name: str, object_name: str) -> str: ...


class ArquivoRepositoryInterface(ABC):
    @abstractmethod
    def salvar(self, nome: str, bucket_name: str, object_name: str) -> int: ...

    @abstractmethod
    def listar(self) -> list[dict]: ...

    @abstractmethod
    def buscar_por_id(self, arquivo_id: int) -> dict | None: ...

    @abstractmethod
    def deletar(self, arquivo_id: int) -> None: ...
