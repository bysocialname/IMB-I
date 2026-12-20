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

## Module 2 : 