class OrderRepository:
    def create(self, session, order):
        session.add(order)
        session.commit()
        return order
