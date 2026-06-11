from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db
from app.pagination import PageParam, PageSizeParam, paginate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=schemas.Page[schemas.ItemOut])
def listar_items(
    loja_id: UUID,
    page: int = PageParam,
    pagesize: int = PageSizeParam,
    db: Session = Depends(get_db),
):
    if not db.get(models.Loja, loja_id):
        raise HTTPException(status_code=404, detail="Loja não encontrada")
    q = db.query(models.Item).filter(models.Item.loja_id == loja_id)
    return paginate(q, page, pagesize)


@router.get("/{item_id}", response_model=schemas.ItemOut)
def obter_item(item_id: UUID, db: Session = Depends(get_db)):
    i = db.get(models.Item, item_id)
    if not i:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return i
