from sqlmodel import select, func
from models.product import Product

class ProductRepository:
    model = Product

    def create(self, session, product: Product):
        session.add(product)
        session.commit()
        session.refresh(product)
        return product

    def list(
        self,
        session,
        search: str | None,
        category: str | None,
        min_price: float | None,
        max_price: float | None,
        skip: int,
        limit: int
    ):
        query = select(Product).where(Product.is_active == True)

        if search:
            query = query.where(
                func.lower(Product.name).contains(search.lower())
            )

        if category:
            query = query.where(
                func.lower(Product.category) == category.lower()
            )

        if min_price is not None:
            query = query.where(Product.price >= min_price)

        if max_price is not None:
            query = query.where(Product.price <= max_price)

        total = session.exec(query).all()
        items = session.exec(query.offset(skip).limit(limit)).all()

        return total, items
