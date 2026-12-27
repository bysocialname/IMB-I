import pytest

from refractoring import (
    Commande,
    calculer_montant_ttc,
    traiter_commandes,
    valider_commande,
)


def test_valider_commande() -> None:
    commande_valide: Commande = {
        "id": "CMD-1",
        "montant": 10000.0,
        "quantite": 2,
        "devise": "XOF",
    }
    resultat = valider_commande(commande_valide, ("XOF", "EUR"))
    assert resultat == (10000.0, 2)

    commande_invalide: Commande = {"quantite": 4}

    with pytest.raises(ValueError):
        valider_commande(commande_invalide, ("XOF", "EUR"))


def test_calculer_montant_ttc() -> None:
    montant_ttc1 = calculer_montant_ttc(30000.0, 1, True, 0.18, 0.10, 50000.0)
    montant_ttc2 = calculer_montant_ttc(20000.0, 3, False, 0.18, 0.10, 50000.0)
    montant_ttc3 = calculer_montant_ttc(30000.0, 1, False, 0.18, 0.10, 50000.0)
    montant_ttc4 = calculer_montant_ttc(20000.0, 3, True, 0.18, 0.10, 50000.0)

    assert montant_ttc1 == 35400.0
    assert montant_ttc2 == 70800.0
    assert montant_ttc3 == 35400.0
    assert montant_ttc4 == 63720.0


def test_traiter_commandes() -> None:
    commandes: list[Commande] = [
        {
            "id": "CMD-001",
            "montant": 10000,
            "quantite": 2,
            "devise": "XOF",
            "fidele": True,
        },
        {"id": "CMD-002", "montant": -5000, "quantite": 1, "devise": "EUR"},
        {"id": "CMD-003", "montant": 20000, "quantite": 3, "devise": "USD"},
        {
            "id": "CMD-004",
            "montant": 15000,
            "quantite": 5,
            "devise": "XOF",
            "fidele": False,
        },
    ]
    bilan = traiter_commandes(commandes)

    assert bilan["nombre_valides"] == 2
    assert bilan["total_ttc"] == 112100.0
