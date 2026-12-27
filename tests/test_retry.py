import pytest

from retry import connecting


def test_connecting_error() -> None:
    with pytest.raises(ConnectionError):
        connecting()


def test_connecting_log() -> None:
    with pytest.raises(ConnectionError):
        connecting() == "Erreur : Internal Server Error"


def test_connecting_true() -> None:
    assert connecting(0.8) == "Ok : Serveur joinable"
