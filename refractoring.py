def valider_commande(
    commande: dict[str, object],
    devises_acceptees: tuple[str, ...]
) -> tuple[bool, str | tuple[float, int]]:
    devise = str(commande.get("devise", "XOF")).upper()
    if devise not in devises_acceptees:
        return False, f"Devise non supportee: {devise}"
    try:
        montant_brut = float(commande["montant"])
        quantite = int(commande.get("quantite", 1))
    except (KeyError, TypeError, ValueError):
        return False, "Montant ou quantite invalide"
    if montant_brut <= 0 or quantite <= 0:
        return False, "Valeurs negatives ou nulles interdites"
    return True, (montant_brut, quantite)

def calculer_montant_ttc(
    montant_brut: float,
    quantite: int,
    est_fidele: bool,
    taux_tva: float,
    remise_fidelite: float,
    seuil_remise: float,
) -> float:
    sous_total = montant_brut * quantite
    remise = sous_total * remise_fidelite if est_fidele and sous_total >= seuil_remise else 0.0
    montant_ht = sous_total - remise
    return montant_ht * (1 + taux_tva)

def afficher_commande(
    bilan: dict[str, object]
) -> None:
    print(f"Commande valide(s) : {bilan['nombre_valides']} commande(s) validees")
    print(f"Montant total TTC : {bilan['total_ttc']} XOF")
    for rejet in bilan["rejets"]:
        print(f"Identifiant: {rejet['id']} - Raison: {rejet['raison']}")
    for valide in bilan["valides"]:
        print(f"Identifiant: {valide['id']} - Montant TTC: {valide['montant_ttc']} XOF")

def traiter_commandes(
    commandes: list[dict[str, object]],
    devises_acceptees: tuple[str, ...] = ("XOF", "EUR"),
    taux_tva: float = 0.18,
    remise_fidelite: float = 0.10,
    seuil_remise: float = 50000.0
) -> dict[str, object]:
    total_ttc_valide = 0.0
    commandes_valides: list[dict[str, object]] = []
    commandes_rejetees: list[dict[str, str]] = []
    for index, commande in enumerate(commandes, start=1):
        identifiant = str(commande.get("id", f"CMD-{index}"))
        est_valide, resultat = valider_commande(commande, devises_acceptees)
        if not est_valide:
            commandes_rejetees.append({
                "id": identifiant,
                "raison": resultat
            })
            continue
        montant_brut, quantite = resultat
        est_fidele = bool(commande.get("fidele", False))
        montant_ttc = calculer_montant_ttc(
            montant_brut,
            quantite,
            est_fidele,
            taux_tva,
            remise_fidelite,
            seuil_remise
        )
        montant_ttc_ronde = round(montant_ttc, 2)
        total_ttc_valide += montant_ttc_ronde
        commandes_valides.append({
            "id": identifiant,
            "montant_ttc": montant_ttc_ronde
        })
    return {
        "nombre_valides": len(commandes_valides),
        "total_ttc": round(total_ttc_valide, 2),
        "rejets": commandes_rejetees,
        "valides": commandes_valides
    }

if __name__ == "__main__":
    commandes_exemple = [
        {"id": "CMD-001", "montant": 10000, "quantite": 2, "devise": "XOF", "fidele": True},
        {"id": "CMD-002", "montant": -5000, "quantite": 1, "devise": "EUR"},
        {"id": "CMD-003", "montant": 20000, "quantite": 3, "devise": "USD"},
        {"id": "CMD-004", "montant": 15000, "quantite": 5, "devise": "XOF", "fidele": False},
    ]
    bilan = traiter_commandes(commandes_exemple)
    afficher_commande(bilan)