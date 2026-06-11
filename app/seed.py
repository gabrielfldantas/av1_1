from datetime import UTC, datetime, timedelta

from faker import Faker

from app.database import Base, SessionLocal, engine
from app.models import Item, Loja, Venda, Vendedor

CIDADES = [
    "São Paulo",
    "Rio de Janeiro",
    "Belo Horizonte",
    "Porto Alegre",
    "Recife",
]

PRODUTOS = [
    ("Camiseta básica", 49.90),
    ("Calça jeans", 159.90),
    ("Tênis esportivo", 299.90),
    ("Boné", 39.90),
    ("Jaqueta", 249.90),
    ("Mochila", 189.90),
    ("Meia (par)", 19.90),
    ("Camisa polo", 89.90),
    ("Bermuda", 79.90),
    ("Vestido", 199.90),
    ("Blusa de frio", 179.90),
    ("Saia", 119.90),
    ("Cinto", 59.90),
    ("Carteira", 99.90),
    ("Óculos de sol", 219.90),
    ("Relógio", 349.90),
    ("Sandália", 139.90),
    ("Chinelo", 29.90),
    ("Cachecol", 49.90),
    ("Luva", 39.90),
]

N_LOJAS = 10
N_VENDEDORES = 20
N_ITENS = 50
N_VENDAS = 1000
SEED = 42


def seed():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    fake = Faker("pt_BR")
    Faker.seed(SEED)
    rng = fake.random
    rng.seed(SEED)

    db = SessionLocal()
    try:
        lojas: list[Loja] = []
        for i in range(N_LOJAS):
            cidade = CIDADES[i % len(CIDADES)]
            nome = f"Loja {fake.last_name()} - {cidade}"
            lojas.append(Loja(nome=nome, cidade=cidade))
        db.add_all(lojas)
        db.flush()

        vendedores: list[Vendedor] = []
        for i in range(N_VENDEDORES):
            loja = lojas[i % N_LOJAS]
            nome = fake.name()
            email = f"{fake.user_name()}{i}@lojas.com"
            vendedores.append(Vendedor(nome=nome, email=email, loja_id=loja.id))
        db.add_all(vendedores)
        db.flush()

        itens: list[Item] = []
        for i in range(N_ITENS):
            loja = lojas[i % N_LOJAS]
            nome, preco_base = PRODUTOS[i % len(PRODUTOS)]
            preco = round(preco_base * rng.uniform(0.85, 1.20), 2)
            itens.append(
                Item(
                    nome=nome,
                    preco=preco,
                    estoque=rng.randint(10, 200),
                    loja_id=loja.id,
                )
            )
        db.add_all(itens)
        db.flush()

        itens_por_loja: dict[int, list[Item]] = {l.id: [] for l in lojas}
        for it in itens:
            itens_por_loja[it.loja_id].append(it)

        agora = datetime.now(UTC)
        vendas: list[Venda] = []
        for _ in range(N_VENDAS):
            vendedor = rng.choice(vendedores)
            item = rng.choice(itens_por_loja[vendedor.loja_id])
            dias = rng.randint(0, 180)
            vendas.append(
                Venda(
                    item_id=item.id,
                    vendedor_id=vendedor.id,
                    quantidade=rng.randint(1, 5),
                    criada_em=agora - timedelta(days=dias, minutes=rng.randint(0, 1440)),
                )
            )
        db.add_all(vendas)
        db.commit()

        print(
            f"Seed OK: {len(lojas)} lojas, {len(vendedores)} vendedores, "
            f"{len(itens)} itens, {len(vendas)} vendas."
        )
    finally:
        db.close()


if __name__ == "__main__":
    seed()
