from fastapi import FastAPI
import models, database
from api import clientes, pratos, pedidos

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.include_router(clientes.router, prefix="/api", tags=["clientes"])
app.include_router(pratos.router, prefix="/api", tags=["pratos"])
app.include_router(pedidos.router, prefix="/api", tags=["pedidos"])