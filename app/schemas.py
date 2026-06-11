from datetime import datetime
from typing import Generic, TypeVar
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr

T = TypeVar("T")


class Page(BaseModel, Generic[T]):
    page: int
    pagesize: int
    total: int
    items: list[T]


class LojaBase(BaseModel):
    nome: str
    cidade: str


class LojaOut(LojaBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID


class VendedorBase(BaseModel):
    nome: str
    email: EmailStr
    loja_id: UUID


class VendedorOut(VendedorBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID


class ItemBase(BaseModel):
    nome: str
    preco: float
    estoque: int = 0
    loja_id: UUID


class ItemOut(ItemBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID


class VendaBase(BaseModel):
    item_id: UUID
    vendedor_id: UUID
    quantidade: int = 1


class VendaOut(VendaBase):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    criada_em: datetime
