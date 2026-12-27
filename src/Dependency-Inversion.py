from dataclasses import dataclass
from typing import Protocol

import pytest


class Notifier(Protocol):
    def send(self, to: str, message: str) -> None: ...


@dataclass(frozen=True, slots=True)
class Order:
    id: int
    email: str
    montant: int


class OrderService:
    def __init__(self, notifier: Notifier) -> None:
        self._notifier = notifier

    def confirm(self, order: Order) -> None:
        if order.montant <= 0:
            raise ValueError("Le montant doit etre positif")
        self._notifier.send(order.email, f"Commande {order.id} confirmer")


class SpyNotifier:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, to: str, message: str) -> None:
        self.sent.append((to, message))


def test_confirm_sends_mail() -> None:
    notifier = SpyNotifier()
    OrderService(notifier).confirm(Order(1, "someone@thing.com", 1400))
    assert notifier.sent == [("someone@thing.com", "Commande 1 confirmer")]


def test_no_confirm() -> None:
    notifier = SpyNotifier()
    with pytest.raises(ValueError):
        OrderService(notifier).confirm(Order(2, "somebody@thing.com", -200))
