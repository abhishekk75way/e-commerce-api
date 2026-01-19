from repositories.product_repo import ProductRepository
from models.product import Product

class ProductService:

    def __init__(self):
        self.repo = ProductRepository()

    def create(self, session, data):
        product = Product(**data.dict())
        return self.repo.create(session, product)

    def list_products(
        self,
        session,
        search: str | None,
        category: str | None,
        min_price: float | None,
        max_price: float | None,
        page: int,
        size: int
    ):
        skip = (page - 1) * size
        total, items = self.repo.list(
            session, search, category, min_price, max_price, skip, size
        )

        return {
            "total": len(total),
            "page": page,
            "size": size,
            "items": items
        }
