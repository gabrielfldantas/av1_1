from fastapi import Query

PageParam = Query(1, ge=1, description="Número da página (começa em 1).")
PageSizeParam = Query(5, ge=1, le=10, description="Itens por página (máx 10).")


def paginate(query, page: int, pagesize: int):
    total = query.count()
    items = query.offset((page - 1) * pagesize).limit(pagesize).all()
    return {"page": page, "pagesize": pagesize, "total": total, "items": items}
