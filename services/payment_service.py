from fastapi import HTTPException
from sqlmodel import select
from models.payment import Payment, PaymentStatus
from models.order import Order, OrderStatus
from repositories.cart_repo import CartRepository
from models.order_item import OrderItem
from models.product import Product


class PaymentService:

    def pay(self, session, payment_id: str):

        payment = session.exec(
            select(Payment).where(Payment.payment_id == payment_id)
        ).first()

        if not payment:
            raise HTTPException(404, "Payment not found")

        if payment.status != PaymentStatus.initiated:
            raise HTTPException(400, "Payment already processed")

        order = session.get(Order, payment.order_id)
        if not order:
            raise HTTPException(404, "Order not found")

        cart_items = CartRepository().get_user_cart(session, order.user_id)

        if not cart_items:
            raise HTTPException(400, "Cart already processed")

        # Create order items
        for item in cart_items:
            product = session.get(Product, item.product_id)

            session.add(
                OrderItem(
                    order_id=order.id,
                    product_id=product.id,
                    product_name=product.name,
                    price=product.price,
                    quantity=item.quantity,
                    subtotal=product.price * item.quantity
                )
            )

        # Update statuses
        payment.status = PaymentStatus.success
        order.status = OrderStatus.paid

        # Clear cart
        for item in cart_items:
            session.delete(item)

        session.commit()

        return {
            "message": "Payment successful",
            "payment_status": payment.status,
            "order_status": order.status,
            "order_id": order.id
        }

    def fail(self, session, payment_id: str):
        payment = session.exec(
            select(Payment).where(Payment.payment_id == payment_id)
        ).first()

        if not payment:
            raise HTTPException(404, "Payment not found")

        if payment.status != PaymentStatus.initiated:
            raise HTTPException(400, "Payment already processed")

        payment.status = PaymentStatus.failed
        session.commit()

        return {
            "message": "Payment failed",
            "payment_status": payment.status,
            "order_id": payment.order_id
        }
