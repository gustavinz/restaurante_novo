from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud, schemas, database

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/pratos/", response_model=schemas.Prato)
def create_prato(prato: schemas.PratoCreate, db: Session = Depends(get_db)):
    return crud.create_prato(db=db, prato=prato)

@router.get("/pratos/", response_model=list[schemas.Prato])
def read_pratos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_pratos(db, skip=skip, limit=limit)

@router.get("/pratos/{prato_id}", response_model=schemas.Prato)
def read_prato(prato_id: int, db: Session = Depends(get_db)):
    db_prato = crud.get_prato(db, prato_id=prato_id)
    if db_prato is None:
        raise HTTPException(status_code=404, detail="Prato não encontrado")
    return db_prato

@router.delete("/pratos/{prato_id}")
def delete_prato(prato_id: int, db: Session = Depends(get_db)):
    db_prato = crud.delete_prato(db, prato_id=prato_id)
    if db_prato is None:
        raise HTTPException(status_code=404, detail="Prato não encontrado")
    return {"mensagem": f"Prato {prato_id} deletado com sucesso"}
