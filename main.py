from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from minio_storage import MinioStorage
from arquivo_repository import SQLiteArquivoRepository
from arquivo_service import ArquivoService

app = FastAPI()

BUCKET_NAME = "contratos"

storage = MinioStorage()
storage.garantir_bucket(BUCKET_NAME)

repository = SQLiteArquivoRepository(db_path="contratos.db")
service = ArquivoService(storage=storage, repository=repository)


@app.get("/", response_class=HTMLResponse)
def index():
    with open("templates/index.html", encoding="utf-8") as f:
        return f.read()


@app.post("/upload")
def upload(arquivo: UploadFile = File(...)):
    resultado = service.upload(
        bucket_name=BUCKET_NAME,
        filename=arquivo.filename,
        file=arquivo.file,
        content_type=arquivo.content_type,
    )
    return resultado


@app.get("/arquivos")
def listar_arquivos():
    return service.listar()


@app.delete("/arquivos/{arquivo_id}")
def deletar_arquivo(arquivo_id: int):
    try:
        service.deletar(arquivo_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return {"mensagem": "Arquivo deletado com sucesso"}


@app.get("/visualizar/{arquivo_id}")
def visualizar(arquivo_id: int):
    try:
        url = service.gerar_url_visualizacao(arquivo_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return {"url": url}
