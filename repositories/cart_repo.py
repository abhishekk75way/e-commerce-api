from sqlmodel import select
from models.cart import CartItem

class CartRepository:

    def get_item(self, session, user_id, product_id):
        return session.exec(
            select(CartItem).where(
                CartItem.user_id == user_id,
                CartItem.product_id == product_id
            )
        ).first()

    def add(self, session, item: CartItem):
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

    def update(self, session, item: CartItem):
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

    def delete(self, session, item: CartItem):
        session.delete(item)
        session.commit()

    def get_user_cart(self, session, user_id):
        return session.exec(
            select(CartItem).where(CartItem.user_id == user_id)
        ).all()
