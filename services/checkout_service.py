from uuid import uuid4
from fastapi import HTTPException
from models.order import Order, OrderStatus
from models.payment import Payment, PaymentStatus
from models.product import Product
from repositories.cart_repo import CartRepository


class CheckoutService:

    def checkout(self, session, user_id: int):

        cart_items = CartRepository().get_user_cart(session, user_id)

        if not cart_items:
            raise HTTPException(400, "Cart is empty")

        total_amount = 0

        for item in cart_items:
            product = session.get(Product, item.product_id)
            if not product:
                raise HTTPException(404, f"Product {item.product_id} not found")

            total_amount += product.price * item.quantity

        try:
            # Create Order ONLY
            order = Order(
                user_id=user_id,
                total_amount=total_amount,
                status=OrderStatus.pending
            )
            session.add(order)
            session.flush()

            # Create Payment ONLY
            payment = Payment(
                order_id=order.id,
                payment_id=str(uuid4()),
                amount=total_amount,
                status=PaymentStatus.initiated
            )
            session.add(payment)

            session.commit()

        except Exception:
            session.rollback()
            raise

        return {
            "order_id": order.id,
            "order_status": order.status,
            "payment_id": payment.payment_id,
            "payment_status": payment.status,
            "payment_url": f"/payments/pay/{payment.payment_id}"
        }
