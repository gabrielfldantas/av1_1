import uuid
from datetime import UTC, datetime

from sqlalchemy import DateTime, ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Loja(Base):
    __tablename__ = "lojas"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(100))
    cidade: Mapped[str] = mapped_column(String(100))

    vendedores: Mapped[list["Vendedor"]] = relationship(back_populates="loja", cascade="all, delete-orphan")
    itens: Mapped[list["Item"]] = relationship(back_populates="loja", cascade="all, delete-orphan")


class Vendedor(Base):
    __tablename__ = "vendedores"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(120), unique=True)
    loja_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("lojas.id"))

    loja: Mapped["Loja"] = relationship(back_populates="vendedores")
    vendas: Mapped[list["Venda"]] = relationship(back_populates="vendedor")


class Item(Base):
    __tablename__ = "itens"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    nome: Mapped[str] = mapped_column(String(100))
    preco: Mapped[float]
    estoque: Mapped[int] = mapped_column(default=0)
    loja_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("lojas.id"))

    loja: Mapped["Loja"] = relationship(back_populates="itens")
    vendas: Mapped[list["Venda"]] = relationship(back_populates="item")


class Venda(Base):
    __tablename__ = "vendas"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    item_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("itens.id"))
    vendedor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("vendedores.id"))
    quantidade: Mapped[int] = mapped_column(default=1)
    criada_em: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(UTC))

    item: Mapped["Item"] = relationship(back_populates="vendas")
    vendedor: Mapped["Vendedor"] = relationship(back_populates="vendas")
