import sqlite3
from interfaces import ArquivoRepositoryInterface


class SQLiteArquivoRepository(ArquivoRepositoryInterface):
    def __init__(self, db_path: str):
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._cursor = self._conn.cursor()
        self._criar_tabela()

    def _criar_tabela(self) -> None:
        self._cursor.execute("""
            CREATE TABLE IF NOT EXISTS arquivos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                bucket_name TEXT NOT NULL,
                object_name TEXT NOT NULL
            )
        """)
        self._conn.commit()

    def salvar(self, nome: str, bucket_name: str, object_name: str) -> int:
        self._cursor.execute(
            "INSERT INTO arquivos (nome, bucket_name, object_name) VALUES (?, ?, ?)",
            (nome, bucket_name, object_name),
        )
        self._conn.commit()
        return self._cursor.lastrowid

    def listar(self) -> list[dict]:
        rows = self._cursor.execute("SELECT id, nome FROM arquivos").fetchall()
        return [{"id": row[0], "nome": row[1]} for row in rows]

    def buscar_por_id(self, arquivo_id: int) -> dict | None:
        row = self._cursor.execute(
            "SELECT id, nome, bucket_name, object_name FROM arquivos WHERE id = ?",
            (arquivo_id,),
        ).fetchone()

        if not row:
            return None

        return {"id": row[0], "nome": row[1], "bucket_name": row[2], "object_name": row[3]}

    def deletar(self, arquivo_id: int) -> None:
        self._cursor.execute("DELETE FROM arquivos WHERE id = ?", (arquivo_id,))
        self._conn.commit()
