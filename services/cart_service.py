from sqlmodel import select
from repositories.cart_repo import CartRepository
from repositories.product_repo import ProductRepository
from models.cart import CartItem


class CartService:

    def __init__(self):
        self.cart_repo = CartRepository()
        self.product_repo = ProductRepository()

    def add_to_cart(self, session, user_id, product_id, quantity):
        product = session.exec(
            select(self.product_repo.model).where(
                self.product_repo.model.id == product_id,
                self.product_repo.model.is_active == True
            )
        ).first()

        if not product:
            raise ValueError("Product not found")

        if product.stock < quantity:
            raise ValueError("Insufficient stock")

        existing = self.cart_repo.get_item(session, user_id, product_id)

        if existing:
            existing.quantity += quantity
            return self.cart_repo.update(session, existing)

        item = CartItem(
            user_id=user_id,
            product_id=product_id,
            quantity=quantity,
            price=product.price   # IMPORTANT for checkout
        )
        return self.cart_repo.add(session, item)

    def update_quantity(self, session, user_id, product_id, quantity):
        item = self.cart_repo.get_item(session, user_id, product_id)
        if not item:
            raise ValueError("Item not in cart")

        item.quantity = quantity
        return self.cart_repo.update(session, item)

    def remove_item(self, session, user_id, product_id):
        item = self.cart_repo.get_item(session, user_id, product_id)
        if not item:
            raise ValueError("Item not found")

        self.cart_repo.delete(session, item)

    def view_cart(self, session, user_id):
        items = self.cart_repo.get_user_cart(session, user_id)

        total = 0
        result = []

        for item in items:
            product = session.exec(
                select(self.product_repo.model).where(
                    self.product_repo.model.id == item.product_id
                )
            ).first()

            subtotal = item.price * item.quantity
            total += subtotal

            result.append({
                "product_id": product.id,
                "name": product.name,
                "price": item.price,
                "quantity": item.quantity,
                "subtotal": subtotal
            })

        return {
            "items": result,
            "total": total
        }

    def get_user_cart(self, session, user_id):
        items = self.cart_repo.get_user_cart(session, user_id)

        if not items:
            return None

        total = sum(item.price * item.quantity for item in items)

        # return an object-like structure
        return type(
            "CartData",
            (),
            {
                "items": items,
                "total": total
            }
        )
