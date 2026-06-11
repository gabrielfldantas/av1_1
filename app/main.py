from fastapi import FastAPI

from app.database import Base, engine
from app.routers import items, lojas, vendas, vendedores

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cadeia de Lojas",
    description="API didática para prática de integrações.",
    version="0.1.0",
)

app.include_router(lojas.router)
app.include_router(vendedores.router)
app.include_router(items.router)
app.include_router(vendas.router)


@app.get("/", tags=["root"])
def root():
    return {"mensagem": "API da cadeia de lojas. Veja /docs para a documentação."}
