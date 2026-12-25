import pytest
from retry import connecting

def test_connecting_error():
    with pytest.raises(ConnectionError):
        connecting(0.6)

def test_connecting_log():
    with pytest.raises(ConnectionError):
        connecting(0.5) == "Erreur : Internal Server Error"

def test_connecting_true():
    assert connecting(0.8) == "Ok : Serveur joinable"
