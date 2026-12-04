"""앱의 겉 — 조립 지점이 돌려주는 객체. 세 쓰임새에 일을 넘긴다."""

from orders.application.order_service import OrderService
from orders.application.outbox_relay import OutboxRelay
from orders.application.points_consumer import PointsConsumer


class OrderingApp:
    def __init__(self, orders: OrderService, relay: OutboxRelay, consumer: PointsConsumer):
        self._orders = orders
        self._relay = relay
        self._consumer = consumer

    def place_order(self, customer_id, amount):
        return self._orders.place_order(customer_id, amount)

    def approve(self, order_id):
        self._orders.approve(order_id)

    def ship(self, order_id):
        self._orders.ship(order_id)

    def status_of(self, order_id):
        return self._orders.status_of(order_id)

    def relay_once(self):
        return self._relay.relay_once()

    def consume(self, message):
        self._consumer.consume(message)

    def points_of(self, customer_id):
        return self._consumer.points_of(customer_id)
