from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.pagination import PageParam, PageSizeParam, paginate

router = APIRouter(prefix="/vendedores", tags=["vendedores"])


@router.get("/", response_model=schemas.Page[schemas.VendedorOut])
def listar_vendedores(
    loja_id: UUID,
    page: int = PageParam,
    pagesize: int = PageSizeParam,
    db: Session = Depends(get_db),
):
    if not db.get(models.Loja, loja_id):
        raise HTTPException(status_code=404, detail="Loja não encontrada")
    q = db.query(models.Vendedor).filter(models.Vendedor.loja_id == loja_id)
    return paginate(q, page, pagesize)


@router.get("/{vendedor_id}", response_model=schemas.VendedorOut)
def obter_vendedor(vendedor_id: UUID, db: Session = Depends(get_db)):
    v = db.get(models.Vendedor, vendedor_id)
    if not v:
        raise HTTPException(status_code=404, detail="Vendedor não encontrado")
    return v
