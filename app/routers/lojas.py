from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.pagination import PageParam, PageSizeParam, paginate

router = APIRouter(prefix="/lojas", tags=["lojas"])


@router.get("/", response_model=schemas.Page[schemas.LojaOut])
def listar_lojas(
    page: int = PageParam,
    pagesize: int = PageSizeParam,
    db: Session = Depends(get_db),
):
    return paginate(db.query(models.Loja), page, pagesize)


@router.get("/{loja_id}", response_model=schemas.LojaOut)
def obter_loja(loja_id: UUID, db: Session = Depends(get_db)):
    loja = db.get(models.Loja, loja_id)
    if not loja:
        raise HTTPException(status_code=404, detail="Loja não encontrada")
    return loja
