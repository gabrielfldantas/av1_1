from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.pagination import PageParam, PageSizeParam, paginate

router = APIRouter(prefix="/vendas", tags=["vendas"])


@router.get("/", response_model=schemas.Page[schemas.VendaOut])
def listar_vendas(
    loja_id: UUID,
    vendedor_id: UUID | None = None,
    item_id: UUID | None = None,
    page: int = PageParam,
    pagesize: int = PageSizeParam,
    db: Session = Depends(get_db),
):
    if not db.get(models.Loja, loja_id):
        raise HTTPException(status_code=404, detail="Loja não encontrada")
    q = (
        db.query(models.Venda)
        .join(models.Vendedor, models.Venda.vendedor_id == models.Vendedor.id)
        .filter(models.Vendedor.loja_id == loja_id)
    )
    if vendedor_id is not None:
        q = q.filter(models.Venda.vendedor_id == vendedor_id)
    if item_id is not None:
        q = q.filter(models.Venda.item_id == item_id)
    return paginate(q, page, pagesize)


@router.get("/{venda_id}", response_model=schemas.VendaOut)
def obter_venda(venda_id: UUID, db: Session = Depends(get_db)):
    v = db.get(models.Venda, venda_id)
    if not v:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    return v
