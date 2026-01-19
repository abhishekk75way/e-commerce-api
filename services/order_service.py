from fastapi import HTTPException
from sqlmodel import select, Session

from models.order import Order, OrderStatus
from models.order_item import OrderItem
from models.payment import Payment, PaymentStatus
from datetime import datetime


class OrderService:

    def get_user_orders(self, session, user_id: int):

        orders = session.exec(
            select(Order)
            .where(Order.user_id == user_id)
            .order_by(Order.created_at.desc())
        ).all()

        return [
            {
                "order_id": order.id,
                "status": order.status,
                "total_amount": order.total_amount,
                "created_at": order.created_at
            }
            for order in orders
        ]

    def get_order_detail(self, session: Session, user_id: int, order_id: int):
        order = session.exec(
            select(Order)
            .where(Order.id == order_id, Order.user_id == user_id)
        ).first()

        if not order:
            raise HTTPException(404, "Order not found")

        items = session.exec(
            select(OrderItem).where(OrderItem.order_id == order.id)
        ).all()

        return {
            "order_id": order.id,
            "status": order.status,
            "total_amount": order.total_amount,
            "created_at": order.created_at,
            "items": [
            {
                "product_id": i.product_id,
                "product_name": i.product_name,
                "price": i.price,
                "quantity": i.quantity,
                "subtotal": i.subtotal,
            }
            for i in items
        ],
    }

    def update_status(
        self,
        session: Session,
        order_id: int,
        user_id: int,
        new_status: OrderStatus,
    ):
        order = session.exec(
            select(Order)
            .where(Order.id == order_id, Order.user_id == user_id)
        ).first()

        if not order:
            raise HTTPException(404, "Order not found")

        if order.status in (OrderStatus.cancelled, OrderStatus.delivered):
            raise HTTPException(
                400,
                f"Order is already {order.status} and cannot be changed"
            )

        if new_status == OrderStatus.cancelled:

            if order.status == OrderStatus.shipped:
                raise HTTPException(
                    400, "Shipped orders cannot be cancelled"
                )

            if order.status == OrderStatus.paid:
                payment = session.exec(
                    select(Payment)
                    .where(Payment.order_id == order.id)
                ).first()

                if payment and payment.status == PaymentStatus.success:
                    payment.status = PaymentStatus.refunded
                    payment.updated_at = datetime.utcnow()
                    session.add(payment)

            order.status = OrderStatus.cancelled

        elif new_status == OrderStatus.paid:

            if order.status != OrderStatus.pending:
                raise HTTPException(400, "Only pending orders can be paid")

            payment = session.exec(
                select(Payment)
                .where(Payment.order_id == order.id)
            ).first()

            if not payment or payment.status != PaymentStatus.success:
                raise HTTPException(400, "Payment not successful")

            order.status = OrderStatus.paid

        elif new_status == OrderStatus.shipped:

            if order.status != OrderStatus.paid:
                raise HTTPException(400, "Only paid orders can be shipped")

            order.status = OrderStatus.shipped

        elif new_status == OrderStatus.delivered:

            if order.status != OrderStatus.shipped:
                raise HTTPException(400, "Only shipped orders can be delivered")

            order.status = OrderStatus.delivered

        else:
            raise HTTPException(400, "Invalid status transition")

        order.updated_at = datetime.utcnow()
        session.add(order)
        session.commit()
        session.refresh(order)

        return {
            "order_id": order.id,
            "status": order.status,
            "updated_at": order.updated_at
        }