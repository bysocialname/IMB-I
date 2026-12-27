# Journal  de Formation IBM

## Module 1 : Exercice Theorique

1. Cinq exigences non fonctionnelles mesurables pour une application de reservation de salles.

| Notations | Exigences non fonctionnelles | Categories |
| --- | --- | --- |
| 1 | 95% des requetes de recherche des utilisateurs repondent en moins de 300ms | Performance |
| 2 | L'application doit etre accessible 99,9% du temps sur l'annee | Disponibilite |
| 3 | L'application doit supporter 500 utilisateurs simultane effectuant des reservation sans degradation des temps de reponse | Scalabilite |
| 4 | 100% des communications entre Client et Serveur doit etre chiffres via le protocole HTTPS | Securite |
| 5 | 99% des nouveaux utilisateurs doivent reussir a reserver une salle en moins de 2 minutes sans aide exterieure | Utilisabilite |

2. Un modele de SDLC pour un logiciel de dossier medical et un autre pour une application mobile de livraison

| Modele SDLC | Logiciels | Justifications |
| --- | --- | --- |
| Modele en V | Logiciel de dossier medical | Ce modele est adapte a l'environnement medical qui necessite de la fiabilite dans les donnes ainsi pour chaque composant mis en place, il faudra le tester avant de l'integrer dans le systeme (ex: Traitement errone des donnees, Insecurite des donnees medicales)|
| Modele Iteratif et Incrementiel | Application mobile de livraison | Ce modele permet de livre un MVP avec les MUST uniquement pour assurer la livraison, ainsi les autres releases vont suivre petit a petit (ex: Deriver du cadrage principal, Systeme minimaliste de base)|

3. Une Definition of Done de huit criteres pour ton propre depot

| Notation | Procedures |
| --- | --- |
| 1 | Conformite fonctionnelle |
| 2 | Qualite du code |
| 3 | Revue par les pairs |
| 4 | Couverture de tests unitaires |
| 5 | Tests d'integration et E2E |
| 6 | Integration Continue CI |
| 7 | Documentation a jour |
| 8 | Delpoiement en pre-production |

4. Le temps de cycle moyen sur un tableau Kanban de 12 taches qui dure 30 jours est :

| Methodes | Formules | Resultats |
| --- | --- | --- |
| Loi de Little | Debit = Nombre de taches/Duree total - WIP = 12 - Temps de cycle moyen = WIP/Debit | Debit = 0.4 - Temps de cycle moyen = 30 jours |
| WIP limite a 3 | Debit = Nombre de tache/Duree total - WIP = 3 - Temps de cycle moyen = WIP/Debit | Debit = 0.4 - Temps de cycle moyen = 7.5 jours |

## Module 2 : Python Avancee

1. Refractorise une fonction de 60 lignes de ton choix en trois fonctions pures et un fonction d'orchestration; ecris un test pour chacune

```python
def traiter_commandes_boutique(
    commandes: list[dict[str, object]],
    taux_tva: float = 0.18,
    remise_fidelite: float = 0.10,
    seuil_fidelite: float = 50000.0,
    devises_acceptees: tuple[str, ...] = ("XOF", "EUR"),
) -> dict[str, object]:
    total_ht_valide = 0.0
    total_ttc_valide = 0.0
    total_remises = 0.0
    commandes_valides: list[dict[str, object]] = []
    commandes_rejetees: list[dict[str, str]] = []

    for index, commande in enumerate(commandes, start=1):
        identifiant = str(commande.get("id", f"CMD-{index}"))
        devise = str(commande.get("devise", "XOF")).upper()

        if devise not in devises_acceptees:
            commandes_rejetees.append(
                {
                    "id": identifiant,
                    "raison": f"Devise non supportée : {devise}",
                }
            )
            continue

        try:
            montant_brut = float(commande["montant"])
            quantite = int(commande.get("quantite", 1))
        except (KeyError, TypeError, ValueError):
            commandes_rejetees.append(
                {
                    "id": identifiant,
                    "raison": "Montant ou quantité invalide",
                }
            )
            continue

        if montant_brut <= 0 or quantite <= 0:
            commandes_rejetees.append(
                {
                    "id": identifiant,
                    "raison": "Valeurs négatives ou nulles interdites",
                }
            )
            continue

        sous_total = montant_brut * quantite
        est_fidele = bool(commande.get("client_fidele", False))
        remise = (
            sous_total * remise_fidelite
            if (est_fidele and sous_total >= seuil_fidelite)
            else 0.0
        )
        montant_ht = sous_total - remise
        montant_ttc = montant_ht * (1 + taux_tva)

        total_remises += remise
        total_ht_valide += montant_ht
        total_ttc_valide += montant_ttc
        commandes_valides.append(
            {
                "id": identifiant,
                "montant_ttc": round(montant_ttc, 2),
            }
        )

    return {
        "nombre_valides": len(commandes_valides),
        "total_ttc": round(total_ttc_valide, 2),
        "rejets": commandes_rejetees,
    }
```

Consulter le fichier refractorise : <a href="src/refractoring.py"> refractoring </a>

2. Implemente un decorateur `retry(times, exceptions)` et teste-le avec une fonction qui echoue deux fois puis reussit.

Consulter le fichier retry : <a href="src/retry.py"> retry </a>

3. Ecris un generateur qui lit un CSV de plusieurs millions de lignes et calcule une moyenne avec une memoire constante.

Consulter le fichier yield : <a href="src/yield.py"> Generateur yield </a>
Data : <a href="donnees.csv"> Fichier CSV</a>

4. Configure `ruff`, `mypy`, `pytest` et `pre-commit` dans un depot neuf et fait passer le tout en vert
![Tout en Vert](success.png)
