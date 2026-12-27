from typing import NotRequired, TypedDict


class Commande(TypedDict):
    id: NotRequired[str]
    montant: NotRequired[float]
    quantite: NotRequired[int]
    devise: NotRequired[str]
    fidele: NotRequired[bool]


class Commande_valide(TypedDict):
    id: str
    montant_ttc: float


class Commande_rejete(TypedDict):
    id: str
    raison: Exception


class Bilan(TypedDict):
    nombre_valides: int
    total_ttc: float
    rejets: list[Commande_rejete]
    valides: list[Commande_valide]


def valider_commande(
    commande: Commande, devises_acceptees: tuple[str, ...]
) -> tuple[float, int]:
    devise = str(commande.get("devise", "XOF")).upper()
    if devise not in devises_acceptees:
        raise ValueError(f"Devise non supportee: {devise}")

    try:
        montant_brut = float(commande["montant"])
        quantite = int(commande.get("quantite", 1))
    except (KeyError, TypeError, ValueError):
        raise ValueError("Montant ou quantite invalide")

    if montant_brut <= 0 or quantite <= 0:
        raise ValueError("Valeurs negatives ou nulles interdites")

    return montant_brut, quantite


def calculer_montant_ttc(
    montant_brut: float,
    quantite: int,
    est_fidele: bool,
    taux_tva: float,
    remise_fidelite: float,
    seuil: float,
) -> float:
    sous = montant_brut * quantite
    r = sous * remise_fidelite if est_fidele and sous >= seuil else 0.0
    montant_ht = sous - r
    return montant_ht * (1 + taux_tva)


def afficher_commande(bilan: Bilan) -> None:
    print(f"Commande valide(s) : {bilan['nombre_valides']}")
    print(f"Montant total TTC : {bilan['total_ttc']} XOF")
    for rejet in bilan["rejets"]:
        print(f"Identifiant: {rejet['id']} - Raison: {rejet['raison']}")
    for valide in bilan["valides"]:
        print(f"Identifiant: {valide['id']}")
        print(f"Montant TTC: {valide['montant_ttc']} XOF")


def traiter_commandes(
    commandes: list[Commande],
    devises_acceptees: tuple[str, ...] = ("XOF", "EUR"),
    taux_tva: float = 0.18,
    remise_fidelite: float = 0.10,
    seuil_remise: float = 50000.0,
) -> Bilan:
    total_ttc_valide = 0.0
    commandes_valides: list[Commande_valide] = []
    commandes_rejetees: list[Commande_rejete] = []
    for index, commande in enumerate(commandes, start=1):
        identifiant = str(commande.get("id", f"CMD-{index}"))

        try:
            resultat = valider_commande(commande, devises_acceptees)
        except Exception as erreur:
            commandes_rejetees.append({"id": identifiant, "raison": erreur})
            continue

        montant_brut, quantite = resultat
        est_fidele = bool(commande.get("fidele", False))
        montant_ttc = calculer_montant_ttc(
            montant_brut,
            quantite,
            est_fidele,
            taux_tva,
            remise_fidelite,
            seuil_remise,
        )
        montant_ttc_ronde = round(montant_ttc, 2)
        total_ttc_valide += montant_ttc_ronde
        commandes_valides.append(
            {"id": identifiant, "montant_ttc": montant_ttc_ronde}
        )
    return {
        "nombre_valides": len(commandes_valides),
        "total_ttc": round(total_ttc_valide, 2),
        "rejets": commandes_rejetees,
        "valides": commandes_valides,
    }


if __name__ == "__main__":
    commandes_exemple: list[Commande] = [
        {
            "id": "CMD-001",
            "montant": 10000,
            "quantite": 2,
            "devise": "XOF",
            "fidele": True,
        },
        {
            "id": "CMD-002",
            "montant": -5000,
            "quantite": 1,
            "devise": "EUR",
        },
        {
            "id": "CMD-003",
            "montant": 20000,
            "quantite": 3,
            "devise": "USD",
        },
        {
            "id": "CMD-004",
            "montant": 15000,
            "quantite": 5,
            "devise": "XOF",
            "fidele": False,
        },
    ]
    bilan = traiter_commandes(commandes_exemple)
    afficher_commande(bilan)
