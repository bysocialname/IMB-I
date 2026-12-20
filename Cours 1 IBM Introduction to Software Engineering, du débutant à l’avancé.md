# Cours 1 IBM : Introduction to Software Engineering, du débutant à l’avancé

Dec 20, 2026 · @DevQuant

## Comment utiliser ce cours

Ce document couvre les 20 compétences du cours 1 d’IBM en 7 modules, chacun avec les notions avancées, du code ou des schémas, les erreurs fréquentes et des exercices.

**Niveau visé.** À la fin, tu sais justifier un choix de conception, écrire du Python propre et testé, structurer une application web en couches et la livrer avec un pipeline automatisé. Tu pars de zéro, sans aucun prérequis : chaque module commence par les bases, continue par une pratique guidée, puis monte jusqu’au niveau avancé.

**Matériel.** Python 3.11 ou plus, Git, VS Code (ou PyCharm), un compte GitHub. Tout le code du document tourne sur ces outils, sans dépendance payante.

**Installation pas à pas (une seule fois).**

1. **Python** : sous Linux, il est presque toujours déjà installé. Vérifie avec `python3 --version`. Sinon, sur Debian ou Ubuntu : `sudo apt install python3 python3-venv python3-pip` (sous Ubuntu, lance d'abord `sudo apt update`). Il faut Python 3.11 ou plus.
2. **VS Code** : télécharge le paquet `.deb` (ou `.rpm`) sur code.visualstudio.com, ou installe-le avec `sudo snap install code --classic`, puis installe l’extension “Python” depuis le panneau des extensions.
3. **Git** : `sudo apt install git` (ou l’équivalent de ta distribution).
4. **GitHub** : crée un compte gratuit sur github.com.
5. **Vérification** : ouvre un terminal (`Ctrl+Alt+T` sur beaucoup de distributions, ou dans VS Code : menu Terminal, puis Nouveau terminal) et tape `python3 --version`, puis `git --version`. Si chaque commande affiche un numéro de version, tout est prêt.

Un **terminal** est une fenêtre où l’on tape des commandes au clavier plutôt que de cliquer ; c’est l’outil de base de tout développeur.

**Particularités de Linux à connaître dès maintenant.**

- La commande s’appelle souvent `python3` et non `python`. Dans tout le document, écris `python3` tant que tu n’es pas dans un environnement virtuel activé ; une fois celui-ci activé, `python` et `pip` fonctionnent normalement.
- Les versions récentes de Debian et d’Ubuntu refusent `pip install` en dehors d’un environnement virtuel (message “externally-managed-environment”). C’est voulu, pour ne pas casser les outils du système. Dans chaque dossier de projet, crée donc d’abord l’environnement : `python3 -m venv .venv`, puis `source .venv/bin/activate`. Le terminal affiche `(.venv)` au début de la ligne ; le module 6 l’explique en détail.
- Pour installer un programme avec `sudo`, ton mot de passe est demandé et ne s’affiche pas pendant la saisie : c’est normal.

**Méthode.** Pour chaque module : lis, recopie et modifie les exemples, fais les exercices, puis fais un commit dans ton dépôt `ibm-cours1`. Tiens un fichier `journal.md` où tu notes ce qui t’a surpris et ce que tu referais autrement.

**Les trois niveaux de chaque module.**

- **Niveau 1, les bases.** Aucun prérequis. Les mots sont définis simplement, avec une image de la vie courante et un premier exemple à essayer.
- **Niveau 2, pratique guidée.** Tu construis une petite chose pas à pas (code ou schéma) et tu vérifies qu’elle fonctionne.
- **Niveau 3, avancé.** Les notions et pratiques d’un développeur professionnel.

N’attaque le niveau 3 d’un module qu’après avoir réussi les exercices du niveau 2. Si un mot t’échappe, reviens au lexique ci-dessous ou au niveau 1.

**Lexique de départ.**

| Mot | Sens simple |
| --- | --- |
| Programme | Suite d’instructions qu’un ordinateur exécute |
| Code source | Le texte de ces instructions, écrit par un humain |
| Langage de programmation | La langue dans laquelle on écrit ces instructions (Python, JavaScript) |
| Algorithme | La méthode, étape par étape, pour résoudre un problème, comme une recette |
| Variable | Une boîte étiquetée qui contient une valeur |
| Fonction | Un petit bloc de code nommé, qu’on peut réutiliser |
| Bug | Une erreur dans un programme |
| Test | Un petit programme qui vérifie qu’un autre programme fait ce qu’il faut |
| Bibliothèque | Du code déjà écrit par d’autres, que tu réutilises |
| Framework | Une structure toute prête pour construire un type d’application |
| Client et serveur | Le client demande (ton navigateur), le serveur répond (un ordinateur distant) |
| API | Une porte d’entrée officielle par laquelle un programme en utilise un autre |
| Base de données | Un classeur géant, organisé et interrogeable, où l’on range des informations |
| Dépôt (repository) | Le dossier d’un projet dont Git garde tout l’historique |
| Commit | Une photo enregistrée de ton projet à un moment donné |
| Déploiement | Mettre une application en ligne pour que d’autres l’utilisent |

**Plan proposé.** Huit semaines, environ 8 heures par semaine, à ajuster selon ton emploi du temps.

| Semaine | Contenu | Livrable |
| --- | --- | --- |
| 1 | Module 1, niveaux 1 et 2 : génie logiciel, cycle de vie | Une page d’exigences pour une petite application |
| 2 | Module 1, niveau 3, puis module 2, niveau 1 : premiers pas en Python | Premiers programmes Python sur GitHub |
| 3 | Module 2, niveaux 2 et 3 : Python propre et testé | Un module Python avec tests |
| 4 | Module 3 : conception, UML, patrons | Un diagramme UML et un patron appliqué |
| 5 | Module 4 : architecture | Une décision d’architecture écrite |
| 6 | Module 5, niveaux 1 et 2 : web de zéro | Une page web et une petite API |
| 7 | Module 5, niveau 3, puis module 6 : outils et environnement | Dépôt reproductible |
| 8 | Module 7 et projet fil rouge | Application déployée avec pipeline CI |

**Carte des 20 compétences.**

| Compétence | Module |
| --- | --- |
| Software Engineering | 1 |
| Software Development Life Cycle | 1 |
| Software Development | 1 |
| Software Development Methodologies | 1 |
| Programming Principles | 2 |
| Python Programming | 2 |
| Computer Programming Tools | 2 |
| Software Design | 3 |
| Unified Modeling Language | 3 |
| Software Design Patterns | 3 |
| Software Architecture | 4 |
| Web Development | 5 |
| Front-End Web Development | 5 |
| Back-End Web Development | 5 |
| Full-Stack Web Development | 5 |
| Web Applications | 5 |
| Software Development Tools | 6 |
| Integrated Development Environments | 6 |
| Development Environment | 6 |
| Application Deployment | 7 |

## Module 1 : génie logiciel, cycle de vie et méthodologies

Le génie logiciel consiste à construire des logiciels de façon systématique et mesurable, et sa difficulté principale n’est pas d’écrire du code mais de le faire évoluer à coût maîtrisé. Ce module couvre quatre compétences : Software Engineering, Software Development Life Cycle, Software Development et Software Development Methodologies.

### Niveau 1 · Les bases

**Qu’est-ce qu’un logiciel ?** Un logiciel est un ensemble de programmes, de données et de documents qui permet d’accomplir une tâche : envoyer un message, payer avec son téléphone, réserver une salle. Un script de dix lignes écrit pour toi seul n’est pas encore un logiciel au sens du génie logiciel ; une application utilisée par des milliers de personnes en est un.

**Pourquoi parler de “génie” ?** Construire une cabane au fond du jardin demande de la bonne volonté. Construire un immeuble demande des plans, des normes, des équipes, des contrôles et de l’entretien. Le génie logiciel (*software engineering*) rassemble les méthodes qui permettent de construire des logiciels “immeubles” : qui marchent, qu’on peut modifier sans tout casser et qui restent fiables dans le temps.

**Les six étapes de la vie d’un logiciel**, avec l’exemple d’une application de réservation de salles :

| Étape | La question | Exemple |
| --- | --- | --- |
| Exigences | Que doit faire le logiciel ? | “Un étudiant peut réserver une salle pour un créneau.” |
| Conception | Comment l’organiser ? | Dessiner les écrans, choisir comment ranger les réservations |
| Programmation | Comment l’écrire ? | Écrire le code en Python |
| Vérification | Marche-t-il vraiment ? | Tester que deux réservations identiques sont refusées |
| Déploiement | Comment le mettre à disposition ? | Le mettre en ligne |
| Maintenance | Comment le faire vivre ? | Corriger les bugs, ajouter des salles |

Cet enchaînement s’appelle le **cycle de vie** du logiciel (SDLC, *Software Development Life Cycle*).

**Deux façons de l’enchaîner.**

- **Cascade** : on termine chaque étape avant la suivante, comme pour un pont. Elle convient quand tout est connu à l’avance.
- **Agile** : on construit par petits morceaux utilisables, on les montre aux utilisateurs, on corrige, on recommence. Elle convient quand on découvre les besoins en avançant, ce qui est le cas le plus fréquent.

**Deux mots à retenir.** Une **exigence** est ce que le logiciel doit faire (exigence *fonctionnelle*) ou une qualité qu’il doit avoir (exigence *non fonctionnelle* : rapide, sûr, facile à utiliser). Une **itération** est un petit cycle complet, de quelques jours à deux semaines, qui produit un morceau utilisable.

**À toi.** Choisis une application que tu utilises tous les jours. Note trois choses qu’elle doit faire et deux qualités qu’on attend d’elle.

### Niveau 2 · Pratique guidée : planifier une mini-application sur papier

Objectif : transformer une idée floue en plan de travail. Prends l’idée “réserver une salle de TD”.

1. **Décris le problème en deux phrases.** Exemple : “Les étudiants ne savent pas quelles salles sont libres. Ils doivent aller demander à l’administration.”
2. **Écris cinq histoires utilisateur** sous la forme “En tant que ..., je veux ..., afin de ...”. Exemple : “En tant qu’étudiant, je veux voir les salles libres demain, afin de choisir un créneau.”
3. **Écris trois exigences non fonctionnelles mesurables.** Exemples : “la liste des salles s’affiche en moins de 2 secondes” ; “seuls les utilisateurs connectés peuvent réserver” ; “les données sont sauvegardées chaque jour”.
4. **Découpe en trois itérations.** Voir les salles libres, puis réserver, puis annuler et recevoir une confirmation.
5. **Crée un tableau Kanban** de trois colonnes (À faire, En cours, Fait) avec une carte par histoire, sur papier ou dans l’onglet Projects de ton dépôt GitHub. Règle : deux cartes en cours au maximum.
6. **Écris une Definition of Done** de cinq critères : code écrit, test qui passe, code relu, documentation à jour, fonctionne sur la machine d’un camarade.

Vérification : explique en une phrase pourquoi les étapes 4 et 5 réduisent le risque. Réponse attendue : on livre vite un petit morceau qu’on peut corriger, au lieu de découvrir une erreur à la fin.

### Niveau 3 · Avancé

Les sections suivantes reprennent chaque compétence en profondeur. Reviens au niveau 1 si un mot t’échappe.

### Software Engineering

- **Complexité essentielle et accidentelle.** Fred Brooks distingue la complexité du problème lui-même (règles métier, cas limites) de celle que nos outils ajoutent. Un bon ingénieur réduit la seconde et organise la première.
- **Dette technique.** Un raccourci de conception se rembourse avec des intérêts : chaque changement futur coûte plus cher. Elle est acceptable si elle est volontaire, notée dans le backlog et remboursée avant qu’elle bloque l’évolution.
- **Évolution.** Un logiciel utilisé doit changer en permanence, sinon il devient obsolète (lois de Lehman). La majeure partie du coût total se joue donc après la première livraison, ce qui justifie de payer la lisibilité et les tests dès le départ.
- **Exigences fonctionnelles et non fonctionnelles.** Le “quoi” (créer une réservation) et les qualités attendues (performance, sécurité, disponibilité, maintenabilité). Une exigence non fonctionnelle doit être mesurable : “95 % des requêtes de recherche répondent en moins de 300 ms à 200 requêtes par seconde”, pas “l’application doit être rapide”.
- **Compromis.** Périmètre, coût et délai sont négociables ; la qualité interne (tests, lisibilité) ne l’est pas, car la sacrifier ralentit tout le reste.

### Software Development Life Cycle (SDLC)

Le SDLC découpe la vie d’un logiciel en phases : exigences, conception, implémentation, vérification, déploiement, maintenance. Les modèles diffèrent par la façon d’enchaîner ces phases.

| Modèle | Principe | Adapté quand | Risque principal |
| --- | --- | --- | --- |
| Cascade | Phases séquentielles, documentées | Exigences stables et connues (réglementaire, matériel) | Retour tardif, changement coûteux |
| En V | Chaque phase de conception a sa phase de test en miroir | Systèmes critiques, vérification formelle | Rigidité |
| Itératif et incrémental | Petites livraisons successives | Exigences qui se précisent en route | Dérive d’architecture sans garde-fous |
| Spirale | Itérations pilotées par l’analyse des risques | Gros projets à forte incertitude | Lourdeur de la gestion du risque |
| DevOps | Boucle continue : planifier, coder, intégrer, déployer, observer | Produit en ligne qui évolue sans cesse | Automatisation insuffisante |

Trois idées avancées à retenir :

1. **Traçabilité.** Chaque exigence mène à un test et à un morceau de code identifiable ; sans cela, on ne sait plus ce qu’un changement casse.
2. **Shift-left.** Plus un défaut est découvert tôt (revue d’exigences, tests unitaires, analyse statique), moins il coûte à corriger.
3. **Definition of Done.** Une liste de critères partagée qui dit quand un travail est terminé (code relu, tests verts, documentation à jour, déployable).

### Software Development

C’est le travail quotidien de transformer des exigences en code livrable. Les pratiques qui séparent un niveau avancé d’un niveau intermédiaire :

- **Petites modifications.** Des pull requests courtes, relues vite, fusionnées souvent. Une branche qui vit trois semaines produit des conflits et des surprises.
- **Pyramide des tests.** Beaucoup de tests unitaires rapides, quelques tests d’intégration, peu de tests de bout en bout. Inverser la pyramide donne une suite lente et fragile.
- **Intégration continue.** Chaque commit déclenche build, tests et analyse ; un build rouge se corrige avant toute nouvelle fonctionnalité.
- **Revue de code.** On y cherche les erreurs de conception et les cas limites, pas le style, que les outils automatiques vérifient déjà.
- **Mesure.** Les quatre indicateurs DORA mesurent la performance d’une équipe : fréquence de déploiement, délai entre commit et production, taux d’échec des changements, temps de rétablissement après incident.

### Software Development Methodologies

- **Scrum.** Trois rôles (Product Owner, Scrum Master, développeurs), des sprints de longueur fixe, cinq événements (sprint, planification, mêlée quotidienne, revue, rétrospective) et trois artefacts (backlog produit, backlog de sprint, incrément). Il fixe un rythme et rend visible l’avancement.
- **Kanban.** Pas de sprint : on visualise le flux et on limite le travail en cours (WIP). La loi de Little relie les trois grandeurs : le temps de cycle moyen est le travail en cours divisé par le débit.

```latex
T_{cycle} = \frac{WIP}{débit}
```

Avec 12 tâches en cours et un débit de 3 tâches par semaine, une tâche met en moyenne 4 semaines ; limiter le WIP à 6 la ramène à 2 semaines sans travailler plus vite.

- **Extreme Programming (XP).** Pratiques techniques : TDD, programmation en binôme, refactoring continu, intégration continue, propriété collective du code. Elle complète Scrum, qui ne dit rien de la façon de coder.
- **Lean.** Éliminer le gaspillage (travail inachevé, attentes, fonctionnalités inutilisées) et optimiser le flux de bout en bout.

**Choisir.** Scrum convient à une équipe stable qui livre par incréments ; Kanban à un flux continu de demandes (support, maintenance) ; XP s’ajoute dès que la qualité du code est en jeu ; une approche dirigée par un plan reste pertinente quand les exigences sont figées par un contrat ou une norme.

### Erreurs fréquentes

- Appeler “agile” une cascade découpée en sprints, sans retour utilisateur.
- Mesurer la vélocité pour comparer des équipes, alors qu’elle n’est valable que dans une équipe.
- Remettre la qualité “au prochain sprint”.

### Exercices

1. Écris cinq exigences non fonctionnelles mesurables pour une application de réservation de salles.
2. Choisis un modèle de SDLC pour un logiciel de dossier médical et un autre pour une application mobile de livraison ; justifie chaque choix en cinq lignes avec deux risques.
3. Rédige une Definition of Done de huit critères pour ton propre dépôt.
4. Sur un tableau Kanban de 12 tâches, note la durée de chacune, calcule le temps de cycle moyen avec la loi de Little, puis refais le calcul avec un WIP limité à 3.

## Module 2 : principes de programmation et Python avancé

Un code avancé se reconnaît à ce qu’on peut le changer sans peur : responsabilités séparées, dépendances injectées, tests rapides. Ce module couvre Programming Principles, Python Programming et Computer Programming Tools.

### Niveau 1 · Les bases : premiers pas en Python

**Programmer, c’est quoi ?** C’est donner à l’ordinateur des instructions précises, dans un langage qu’il comprend. L’ordinateur exécute exactement ce que tu écris, sans deviner ce que tu voulais dire : c’est pourquoi les détails comptent. Python est un langage lisible, idéal pour débuter et utilisé aussi par des professionnels.

**Ton premier programme.** Dans VS Code, crée un dossier `ibm-cours1`, puis un fichier `bonjour.py` :

```python
nom = "Awa"
print("Bonjour", nom)
```

Ouvre un terminal dans ce dossier et lance `python3 bonjour.py`. Tu dois voir `Bonjour Awa`.

**Les briques de base.** Les huit idées ci-dessous suffisent pour écrire de vrais petits programmes. Recopie le code, lance-le, puis modifie-le pour voir ce qui change.

```python
age = 21                       # entier (int)
taille = 1.75                  # nombre à virgule (float)
prenom = "Awa"                 # texte (str)
majeur = age >= 18             # vrai ou faux (bool)

notes = [12, 15.5, 9, 17]      # liste : une suite de valeurs
etudiant = {"nom": "Awa", "groupe": 1}   # dictionnaire : des paires clé et valeur

if majeur:                     # condition : choisir selon un cas
    print(prenom, "est majeur(e)")
else:
    print(prenom, "est mineur(e)")

for note in notes:             # boucle : répéter pour chaque élément
    print("Note :", note)


def moyenne(valeurs):          # fonction : un bloc réutilisable
    return sum(valeurs) / len(valeurs)


print("Moyenne :", moyenne(notes))
```

Points à retenir :

- Une **variable** est une boîte étiquetée : `age = 21` range 21 dans la boîte `age`.
- Python **indente** (décale) les lignes d’un bloc de quatre espaces : l’indentation fait partie de la syntaxe.
- Une **fonction** se définit avec `def`, reçoit des paramètres et rend un résultat avec `return`.
- `#` démarre un commentaire, ignoré par Python et destiné aux humains.

**Lire une erreur.** Quand Python plante, il affiche un message (*traceback*). Lis-le **de bas en haut** : la dernière ligne dit le type d’erreur (`NameError`, `TypeError`, `IndentationError`), la ligne au-dessus indique où. Une erreur n’est pas un échec : c’est une indication, et tout développeur en lit des dizaines par jour.

**À toi.** Écris un programme qui affiche la table de multiplication de 7 de 1 à 10 avec une boucle `for i in range(1, 11):`.

### Niveau 2 · Pratique guidée : un petit projet testé et publié

Tu vas écrire une fonction `moyenne`, la tester automatiquement, puis la publier sur GitHub.

**Étape 1 : écrire le code.** Fichier `moyenne.py` :

```python
def moyenne(notes):
    if not notes:
        raise ValueError("la liste de notes est vide")
    return sum(notes) / len(notes)


if __name__ == "__main__":
    print(moyenne([12, 15.5, 9, 17]))
```

Lance `python3 moyenne.py` : tu dois obtenir `13.375`. Le test `if __name__ == "__main__":` signifie “exécute ceci seulement quand on lance ce fichier directement”, pas quand un autre fichier l’importe.

**Étape 2 : écris un test.** Crée d’abord l’environnement virtuel du projet : `python3 -m venv .venv`, puis active-le avec `source .venv/bin/activate` (le prompt affiche `(.venv)`). Installe ensuite pytest avec `pip install pytest`, puis crée un fichier `test_moyenne.py` dans le même dossier.

```python
import pytest
from moyenne import moyenne


def test_moyenne_simple():
    assert moyenne([10, 20]) == 15


def test_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])
```

Lance `pytest` : deux tests passent. Casse volontairement la fonction (par exemple remplace `/` par `*`), relance, et regarde le test échouer : c’est à cela qu’il sert.

**Étape 3 : sauvegarder avec Git.** Dans le terminal, dans le dossier du projet :

```bash
git init
git add .
git commit -m "feat: calcul de moyenne avec tests"
```

Puis crée un dépôt vide `ibm-cours1` sur github.com, copie son adresse et envoie ton travail :

```bash
git branch -M main
git remote add origin https://github.com/TON-NOM/ibm-cours1.git
git push -u origin main
```

Remplace `TON-NOM` par ton nom d’utilisateur GitHub. Ton code est maintenant sauvegardé en ligne, avec son historique.

**Trois bonnes habitudes dès maintenant :** des noms qui disent ce que font les choses (`moyenne`, pas `m`), des fonctions courtes qui font une seule chose, et un test pour chaque règle que tu écris.

**Exercices.**

1. Ajoute une fonction `note_max(notes)` et ses deux tests (cas normal, liste vide).
2. Écris une fonction `mention(moyenne)` qui renvoie “Passable”, “Assez bien”, “Bien” ou “Très bien” selon des seuils que tu choisis, avec un test par seuil.
3. Fais un commit par fonction, avec un message clair, puis envoie tout sur GitHub.

### Niveau 3 · Avancé

Les sections suivantes reprennent les principes de programmation, le Python avancé et les outils en profondeur.

### Programming Principles

- **KISS, DRY, YAGNI.** La solution la plus simple qui marche ; une connaissance exprimée à un seul endroit (DRY porte sur la connaissance, pas sur le texte : deux morceaux de code identiques par hasard ne se factorisent pas) ; ne pas coder ce dont personne n’a besoin aujourd’hui.
- **Séparation des responsabilités.** Un module a une raison de changer. Calcul métier, accès aux données et affichage vivent dans des endroits distincts.
- **SOLID.** Cinq principes pour la programmation objet :
  - *Single Responsibility* : une classe, une raison de changer.
  - *Open/Closed* : on ajoute un comportement sans modifier le code existant (par exemple en ajoutant une classe qui respecte une interface).
  - *Liskov Substitution* : une sous-classe peut remplacer sa classe mère sans surprise pour l’appelant.
  - *Interface Segregation* : plusieurs petites interfaces valent mieux qu’une grosse.
  - *Dependency Inversion* : le code métier dépend d’abstractions, pas de détails comme une base de données ou un service d’e-mail.
- **Composition plutôt qu’héritage.** L’héritage fige une relation et propage les changements ; la composition assemble des objets qui collaborent.
- **Loi de Déméter.** Un objet parle à ses voisins directs, pas aux voisins de ses voisins (`a.b.c.d()` signale un couplage fort).
- **Fonctions pures et immutabilité.** Une fonction qui dépend seulement de ses arguments et ne modifie rien est triviale à tester et à raisonner.
- **Échouer vite.** Vérifier les invariants à l’entrée et lever une erreur explicite plutôt que propager une valeur invalide.
- **Complexité algorithmique.** Savoir distinguer O(1), O(log n), O(n), O(n log n) et O(n²) et repérer une boucle imbriquée sur de grandes données avant qu’elle ne pèse en production.

Exemple d’inversion de dépendance : `OrderService` ne connaît que le contrat `Notifier`, ce qui permet de le tester avec un faux.

```python
from dataclasses import dataclass
from typing import Protocol


class Notifier(Protocol):
    def send(self, to: str, message: str) -> None: ...


@dataclass(frozen=True, slots=True)
class Order:
    id: int
    email: str
    total_cents: int


class OrderService:
    def __init__(self, notifier: Notifier) -> None:
        self._notifier = notifier

    def confirm(self, order: Order) -> None:
        if order.total_cents <= 0:
            raise ValueError("total must be positive")
        self._notifier.send(order.email, f"Order {order.id} confirmed")


class FakeNotifier:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def send(self, to: str, message: str) -> None:
        self.sent.append((to, message))


def test_confirm_sends_mail():
    notifier = FakeNotifier()
    OrderService(notifier).confirm(Order(1, "a@b.sn", 1500))
    assert notifier.sent == [("a@b.sn", "Order 1 confirmed")]
```

### Python Programming

Les notions qui font passer de “ça marche” à “c’est idiomatique et robuste” :

- **Modèle de données.** Les méthodes spéciales (`__repr__`, `__eq__`, `__iter__`, `__enter__`) font réagir tes objets aux opérateurs et aux instructions du langage.
- **Itérateurs et générateurs.** Un générateur produit les valeurs à la demande et traite un fichier de plusieurs gigaoctets avec une mémoire constante.
- **Décorateurs et gestionnaires de contexte.** Ajouter un comportement transversal (mesure, cache, journal) ou garantir un nettoyage (`with`) sans répéter de code.
- **Typage statique.** Les annotations, `Protocol`, `TypedDict` et `Generic` documentent le code et permettent à `mypy` de détecter des erreurs avant l’exécution.
- **Concurrence.** Le GIL empêche deux threads d’exécuter du bytecode Python en même temps : les threads et `asyncio` aident pour les attentes d’entrées-sorties (réseau, disque), `multiprocessing` pour le calcul intensif.
- **EAFP.** Il est plus pythonique d’essayer et de gérer l’exception (`try/except KeyError`) que de vérifier chaque condition avant.
- **Piège classique.** Un argument par défaut mutable (`def f(x=[])`) est créé une seule fois et partagé entre les appels ; on utilise `None` puis on crée la liste dans la fonction.

```python
import time
from functools import lru_cache, wraps


def timed(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            print(f"{fn.__name__}: {time.perf_counter() - start:.4f}s")
    return wrapper


@timed
@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def read_lines(path: str):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def only_errors(lines):
    return (line for line in lines if "ERROR" in line)


# pipeline paresseux : aucune ligne n'est chargée avant la boucle
for line in only_errors(read_lines("app.log")):
    print(line)
```

### Computer Programming Tools

Ce sont les outils qui accélèrent l’écriture et la vérification du code lui-même. Lance-les en local, puis dans l’intégration continue.

| Outil | Rôle | Exemple de commande |
| --- | --- | --- |
| Interpréteur Python | Exécute le code | `python -m app` |
| Environnement virtuel | Isole les dépendances d’un projet | `python3 -m venv .venv` |
| pytest | Tests, fixtures, paramétrage | `pytest -q` |
| coverage | Mesure les lignes exécutées par les tests | `coverage run -m pytest && coverage report` |
| Ruff | Linter et formateur | `ruff check . && ruff format .` |
| mypy | Vérification des types | `mypy src` |
| Debugger | Arrêt et inspection pas à pas | `breakpoint()` puis `n`, `s`, `c`, `p var` |
| cProfile | Trouve les fonctions lentes | `python -m cProfile -s cumtime script.py` |
| pre-commit | Lance les vérifications avant chaque commit | `pre-commit run --all-files` |

### Erreurs fréquentes

- Une classe “Manager” ou “Utils” qui fait tout.
- Capturer `Exception` sans rien en faire, ce qui cache les bugs.
- Optimiser avant de mesurer : on profile d’abord.

### Exercices

1. Refactorise une fonction de 60 lignes de ton choix en trois fonctions pures et une fonction d’orchestration ; écris un test pour chacune.
2. Implémente un décorateur `retry(times, exceptions)` et teste-le avec une fonction qui échoue deux fois puis réussit.
3. Écris un générateur qui lit un CSV de plusieurs millions de lignes et calcule une moyenne avec une mémoire constante.
4. Configure `ruff`, `mypy`, `pytest` et `pre-commit` dans un dépôt neuf et fais passer le tout au vert.

## Module 3 : conception logicielle, UML et design patterns

Concevoir, c’est décider à l’avance où le code pourra changer facilement et où il sera figé. Ce module couvre Software Design, Unified Modeling Language et Software Design Patterns.

### Niveau 1 · Les bases : penser en objets et dessiner un plan

**Concevoir, c’est dessiner avant de construire.** Un architecte ne commence pas par poser des briques : il fait un plan. La conception logicielle fait la même chose : avant d’écrire du code, on décide quelles pièces composent le programme et comment elles se parlent.

**Penser en objets.** Dans la vie, une bibliothèque contient des livres et des membres. En programmation orientée objet, on représente chaque chose par :

- une **classe** : le moule, qui décrit ce qu’est un livre (un titre, un auteur) et ce qu’on peut faire avec (l’emprunter, le rendre) ;
- un **objet** : un livre précis fabriqué avec ce moule ;
- des **attributs** (les informations) et des **méthodes** (les actions).

```python
class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
        self.disponible = True

    def emprunter(self):
        if not self.disponible:
            raise ValueError("livre déjà emprunté")
        self.disponible = False

    def rendre(self):
        self.disponible = True


livre = Livre("Une si longue lettre", "Mariama Bâ")
livre.emprunter()
print(livre.disponible)   # False
```

`__init__` s’exécute à la création de l’objet ; `self` désigne l’objet lui-même.

**UML, la langue des plans.** UML est un ensemble de dessins standards pour montrer la structure d’un programme. Le dessin de base, le *diagramme de classes*, représente chaque classe par un rectangle (nom, attributs, méthodes) et relie les classes par des traits. Deux relations suffisent pour commencer : “**a un**” (un membre *a des* emprunts) et “**est un**” (un étudiant *est un* membre, ce qu’on appelle l’héritage).

**Un patron de conception**, c’est une recette éprouvée pour un problème qui revient souvent, comme un patron de couture pour un vêtement. On ne réinvente pas la roue : on reconnaît le problème, puis on applique la recette.

**À toi.** Pour une “voiture”, note trois attributs et deux méthodes. Pour un “compte bancaire”, fais de même, puis dis quelle règle éviterait un solde négatif.

### Niveau 2 · Pratique guidée : modéliser une bibliothèque universitaire

1. **Repère les noms et les verbes** dans cette phrase : “Un membre emprunte un livre pour une durée limitée ; le livre doit être rendu.” Les noms deviennent des classes candidates (Membre, Livre, Emprunt), les verbes des méthodes (emprunter, rendre).
2. **Dessine le diagramme de classes.** Colle ce texte dans un fichier `.md` sur GitHub ou dans un éditeur Mermaid pour voir le dessin :

```mermaid
classDiagram
    class Membre {
        +str nom
        +emprunter(livre)
    }
    class Livre {
        +str titre
        +bool disponible
    }
    class Emprunt {
        +date debut
        +date fin
    }
    Membre "1" --> "0..*" Emprunt
    Emprunt "*" --> "1" Livre
```

Lecture : un membre a zéro, un ou plusieurs emprunts ; chaque emprunt concerne exactement un livre.

**3. Écris le code** de `Livre` ci-dessus et ajoute une classe `Membre` avec une liste `emprunts` et une méthode `emprunter(livre)` qui appelle `livre.emprunter()`.

**4. Teste.** Un livre emprunté ne peut pas l’être une seconde fois (utilise `pytest.raises(ValueError)`).

**5. Premier patron, Strategy.** Quand une règle de calcul varie (le prix du billet selon le tarif), on écrit une fonction par règle et on choisit celle qu’on veut :

```python
def plein_tarif(prix):
    return prix


def tarif_etudiant(prix):
    return prix * 70 // 100


def facturer(prix, tarif=plein_tarif):
    return tarif(prix)


print(facturer(1000))                  # 1000
print(facturer(1000, tarif_etudiant))  # 700
```

Ajouter un tarif senior ne demande aucune modification de `facturer`, et c’est la première raison d’utiliser un patron : ajouter sans casser.

**Exercices.**

1. Dessine le diagramme de classes d’une application de transport urbain (Ligne, Arrêt, Bus, Trajet) et écris la classe `Bus` avec une méthode `embarquer(nombre)` qui refuse de dépasser la capacité.
2. Dessine le diagramme de séquence “un membre emprunte un livre” avec les participants Membre, Bibliothèque, Livre.
3. Ajoute un tarif “senior” à l’exemple Strategy sans toucher à `facturer`.

### Niveau 3 · Avancé

Les sections suivantes approfondissent la conception, UML et les patrons de conception.

### Software Design

- **Cohésion et couplage.** Un bon module regroupe des éléments qui changent ensemble (forte cohésion) et en connaît peu sur les autres (faible couplage). Ces deux notions permettent de comparer deux conceptions sans opinion.
- **Dissimulation d’information.** Chaque module cache une décision susceptible de changer (format de stockage, fournisseur de paiement) derrière une interface stable (Parnas).
- **Identifier ce qui varie.** On isole les points d’évolution probables (règles de remise, canaux de notification) et on laisse stable le reste.
- **Modèle du domaine.** On reprère les *entités* (identité qui dure : une commande), les *objets-valeurs* (définis par leurs valeurs, immuables : un montant, une adresse) et les *agrégats* (groupes cohérents modifiés ensemble, avec une racine unique). Le vocabulaire du code reprend celui du métier.
- **Conception d’API.** Une interface publique est un engagement : on ne retire pas un champ ou un paramètre sans période de transition ; on ajoute plutôt qu’on ne modifie.
- **Testabilité.** Un code difficile à tester est souvent mal découpé : trop de dépendances cachées, état global, effets de bord mélangés au calcul.

Démarche type : exigences, puis modèle du domaine, puis responsabilités de chaque classe (fiches CRC : Classe, Responsabilité, Collaborateurs), puis interfaces, puis raffinements à chaque itération. Une conception se juge sur sa capacité à absorber le prochain changement réaliste, pas sur son élégance.

### Unified Modeling Language (UML)

UML est un langage graphique standard pour décrire un système. Il comprend des diagrammes structurels (classes, composants, déploiement, paquetages) et comportementaux (cas d’utilisation, séquence, activités, états-transitions).

**Relations de classes à savoir lire sans hésiter.**

- *Association* : A connaît B, avec une multiplicité (`1`, `0..*`, `1..*`).
- *Agrégation* (losange vide) : un tout et ses parties, qui peuvent exister seules.
- *Composition* (losange plein) : les parties disparaissent avec le tout (une ligne de commande n’existe pas sans sa commande).
- *Héritage* : flèche à tête triangulaire vers la classe mère.
- *Réalisation* : une classe implémente une interface (pointillés, tête triangulaire).
- *Dépendance* : flèche pointillée, utilisation ponctuelle.

**Trois usages d’UML** selon Martin Fowler : esquisse pour discuter, plan détaillé pour décrire une conception, ou langage de programmation (génération de code, rare). Le niveau avancé consiste à dessiner peu mais juste : un diagramme de séquence pour un scénario critique, un diagramme de classes pour le cœur du domaine, un diagramme d’états pour tout objet au cycle de vie complexe.

Les deux exemples ci-dessous utilisent la syntaxe Mermaid, que GitHub et VS Code savent dessiner.

```mermaid
classDiagram
    class Customer {
        +int id
        +str email
    }
    class Order {
        +int id
        +confirm()
    }
    class OrderLine {
        +int quantity
        +int unitPriceCents
    }
    Customer "1" --> "0..*" Order : passe
    Order "1" *-- "1..*" OrderLine : contient
```

```mermaid
sequenceDiagram
    actor Client
    participant API
    participant Service as OrderService
    participant DB
    Client->>API: POST /orders
    API->>Service: confirm(order)
    Service->>DB: save(order)
    DB-->>Service: ok
    Service-->>API: commande confirmée
    API-->>Client: 201 Created
```

### Software Design Patterns

Un patron de conception est une solution éprouvée à un problème de conception récurrent, avec son contexte et ses compromis. Le catalogue du Gang of Four (GoF) en décrit 23, en trois familles.

| Famille | Patrons courants | Problème résolu |
| --- | --- | --- |
| Création | Factory Method, Abstract Factory, Builder, Singleton | Créer des objets sans coupler le code à leur classe concrète |
| Structure | Adapter, Decorator, Facade, Proxy, Composite | Assembler des objets et adapter des interfaces |
| Comportement | Strategy, Observer, Command, State, Template Method, Chain of Responsibility | Répartir les responsabilités et faire varier un comportement |

**Strategy** : plusieurs algorithmes interchangeables derrière une même signature. En Python, une fonction suffit.

```python
from typing import Callable

Discount = Callable[[int], int]


def no_discount(total_cents: int) -> int:
    return total_cents


def percent(p: int) -> Discount:
    def apply(total_cents: int) -> int:
        return total_cents * (100 - p) // 100
    return apply


def checkout(total_cents: int, discount: Discount = no_discount) -> int:
    return discount(total_cents)


assert checkout(10_000, percent(15)) == 8_500
```

**Observer** : un émetteur prévient des abonnés sans les connaître, ce qui découple “commande confirmée” de “envoyer un e-mail”.

```python
from collections import defaultdict
from typing import Callable

Handler = Callable[[dict], None]


class EventBus:
    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = defaultdict(list)

    def subscribe(self, event: str, handler: Handler) -> None:
        self._handlers[event].append(handler)

    def publish(self, event: str, payload: dict) -> None:
        for handler in self._handlers[event]:
            handler(payload)


bus = EventBus()
bus.subscribe("order.confirmed", lambda p: print("mail à", p["email"]))
bus.publish("order.confirmed", {"email": "a@b.sn"})
```

**Points de maîtrise avancée.**

- Un patron répond à un problème qu’on a vraiment : l’appliquer par réflexe ajoute de la complexité sans bénéfice.
- Les fonctions de première classe de Python remplacent plusieurs patrons (Strategy, Command, Template Method).
- Le patron *Decorator* ne se confond pas avec les décorateurs Python, même si l’idée est voisine.
- Le *Singleton* est un état global déguisé : il complique les tests ; on lui préfère l’injection d’une instance unique.
- Hors GoF, trois patrons d’application sont incontournables : *Repository* (accès aux données derrière une interface de collection), *Unit of Work* (regrouper des modifications en une transaction) et *Dependency Injection*.
- Anti-patrons à reconnaître : God Object, Spaghetti Code, Golden Hammer (appliquer partout son outil favori), Copier-coller.

### Erreurs fréquentes

- Dessiner un diagramme de classes de tout le système, qui n’est plus lu après la première semaine.
- Créer une interface par classe “au cas où”.
- Confondre agrégation et composition.

### Exercices

1. Modélise une plateforme de réservation de billets de bus : entités, objets-valeurs, agrégats et leurs relations, dans un diagramme de classes Mermaid.
2. Dessine le diagramme de séquence de l’annulation d’une réservation avec remboursement, y compris le cas d’échec du paiement.
3. Implémente Strategy pour trois modes de livraison, puis ajoute un quatrième sans modifier la fonction de calcul.
4. Retrouve dans un de tes anciens projets un God Object et découpe-le en trois responsabilités.

## Module 4 : architecture logicielle

L’architecture rassemble les décisions structurantes qui seront difficiles à changer plus tard, et elle se juge sur les qualités attendues du système, pas sur la mode du moment. Ce module couvre la compétence Software Architecture.

### Niveau 1 · Les bases : l’ossature d’un logiciel

**L’architecture, c’est l’ossature.** Quand on bâtit un immeuble, certaines décisions sont faciles à changer (la couleur d’un mur) et d’autres presque impossibles une fois bâti (les fondations, le nombre d’étages). L’architecture logicielle regroupe les secondes : la façon dont le programme est découpé en grandes parties et dont ces parties communiquent.

**Les trois rôles d’une application.** Presque toutes les applications se composent de trois rôles :

- la **présentation** : ce que l’utilisateur voit et touche (pages, boutons) ;
- la **logique métier** : les règles du métier (une salle ne peut pas être réservée deux fois) ;
- les **données** : le stockage des informations (une base de données, un fichier).

**L’image du restaurant.** La salle est la présentation, la cuisine est la logique métier, la réserve est les données. Le serveur porte les commandes de la salle à la cuisine ; la cuisine va chercher les ingrédients à la réserve. Le client n’entre pas dans la réserve. Cette organisation s’appelle une **architecture en couches**.

**Pourquoi séparer ?** Si tout est mélangé dans un seul fichier, changer la façon de stocker les données oblige à réécrire l’affichage. Avec des couches, on change une partie sans toucher les autres.

**Monolithe ou microservices ?** Un **monolithe** est une application d’un seul bloc : un grand magasin. Les **microservices** sont de nombreux petits services indépendants : un marché de petits stands. Le grand magasin est plus simple à ouvrir ; le marché permet à chaque stand d’évoluer seul, mais demande beaucoup plus d’organisation. On commence presque toujours par le grand magasin.

**Qualités attendues.** Une architecture se choisit pour satisfaire des qualités : rapidité, sécurité, facilité de modification, capacité à grandir. On ne peut pas toutes les maximiser en même temps : on choisit celles qui comptent le plus pour ce projet.

**À toi.** Pour une application de paiement mobile, associe ces éléments à une couche : l’écran de saisie du montant, la règle “solde suffisant”, la table des transactions.

### Niveau 2 · Pratique guidée : trois couches en Python

Tu vas séparer l’application de réservation en trois fichiers, un par rôle.

**Étape 1 : la structure.**

```text
reservations/
  src/
    repository.py   # données : où l'on range les réservations
    service.py      # métier : les règles
    web.py          # présentation : ce que l'utilisateur déclenche
  tests/
    test_service.py
```

**Étape 2 : la couche données.** Elle sait ranger et retrouver, rien d’autre.

```python
# repository.py
class ReservationRepository:
    def __init__(self):
        self._items = []

    def add(self, room, slot):
        self._items.append((room, slot))

    def exists(self, room, slot):
        return (room, slot) in self._items
```

**Étape 3 : la couche métier.** Elle porte la règle “pas de double réservation” et ne sait rien de la façon dont on stocke.

```python
# service.py
class ReservationService:
    def __init__(self, repository):
        self._repository = repository

    def reserve(self, room, slot):
        if self._repository.exists(room, slot):
            raise ValueError("salle déjà réservée sur ce créneau")
        self._repository.add(room, slot)
```

**Étape 4 : un test de la règle métier**, sans rien d’autre que les deux couches du bas.

```python
# tests/test_service.py
import pytest
from src.repository import ReservationRepository
from src.service import ReservationService


def test_double_reservation_refusee():
    service = ReservationService(ReservationRepository())
    service.reserve("A1", "lundi 10h")
    with pytest.raises(ValueError):
        service.reserve("A1", "lundi 10h")
```

Si `pytest` ne trouve pas le dossier `src`, ajoute un fichier vide `src/__init__.py` et lance `pytest` depuis le dossier `reservations`.

**Étape 5 : mesurer le bénéfice.** Remplace `ReservationRepository` par une version qui écrit dans un fichier au lieu d’une liste : le fichier `service.py` et son test ne changent pas d’une ligne. C’est l’intérêt des couches.

**Étape 6 : ta première décision écrite.** Crée un fichier `docs/adr-001.md` de quatre lignes : le contexte (petite équipe, petit projet), la décision (un monolithe en trois couches), les conséquences (simple à tester, à extraire plus tard si besoin). Les décisions écrites sont le meilleur remède à “pourquoi a-t-on fait ça ?” six mois plus tard.

**Exercices.**

1. Ajoute `cancel(room, slot)` au service et au dépôt, avec deux tests (cas normal, créneau inexistant).
2. Dessine un schéma à trois boîtes et des flèches montrant qui appelle qui ; vérifie que la couche données n’appelle jamais la couche métier.
3. Pour trois projets (un blog personnel, une banque en ligne, un réseau social mondial), dis si tu choisirais un monolithe ou des microservices et pourquoi en deux lignes.

### Niveau 3 · Avancé

Les sections suivantes approfondissent les qualités, les styles, la documentation d’une architecture et ses compromis.

### Partir des qualités attendues

On choisit une architecture pour satisfaire des *attributs de qualité* : performance, disponibilité, sécurité, modifiabilité, testabilité, facilité de déploiement. Ils entrent en conflit (plus de sécurité ou de répartition coûte en latence et en simplicité) : l’architecte arbitre et écrit pourquoi.

Pour les rendre précis, on écrit des **scénarios de qualité** : source, stimulus, environnement, réponse, mesure. Exemple : “un client (source) lance 500 recherches par seconde (stimulus) en heure de pointe (environnement) ; le système répond (réponse) en moins de 300 ms pour 95 % des requêtes (mesure)”.

### Les grands styles

| Style | Idée | Force | Coût | À choisir quand |
| --- | --- | --- | --- | --- |
| Monolithe modulaire | Un seul déploiement, modules internes bien séparés | Simple à développer, tester, déployer | Montée en charge d’un bloc | Départ de la plupart des produits |
| En couches | Présentation, métier, données empilées | Compréhension immédiate | Le métier finit par dépendre de la base | Applications de gestion classiques |
| Hexagonale (ports et adaptateurs) | Le domaine au centre, entouré d’adaptateurs (web, base, files) | Domaine testable sans infrastructure | Un peu plus de code d’interface | Logique métier riche |
| Microservices | Services petits, indépendants, un déploiement chacun | Évolution et montée en charge par équipe | Réseau, cohérence des données, exploitation | Plusieurs équipes, domaines nets, charge inégale |
| Événementielle | Composants qui réagissent à des événements | Découplage, traitement asynchrone | Débogage, ordre et doublons | Flux de données, intégrations |
| Serverless | Fonctions déclenchées à la demande chez un fournisseur | Pas de serveur à gérer, paiement à l’usage | Dépendance au fournisseur, démarrage à froid | Charges irrégulières |

**Règle de dépendance.** Dans une architecture hexagonale ou “clean”, les dépendances du code pointent toujours vers le domaine : le métier ne connaît ni le framework web ni la base de données. C’est l’inversion de dépendance du module 2, appliquée à l’échelle d’une application.

*Diagram: Toutes les dépendances pointent vers le domaine (architecture hexagonale · 1 domaine, 4 adaptateurs)*

Les adaptateurs web et base de données dépendent du domaine, jamais l’inverse.

### Microservices : le prix à connaître

- Un appel de fonction devient un appel réseau : latence, pannes partielles, délais d’attente, nouvelles tentatives qui exigent des opérations *idempotentes*.
- Chaque service possède ses données : plus de transaction unique, donc de la cohérence éventuelle et des compensations.
- Le théorème CAP rappelle qu’en cas de partition réseau, un système réparti choisit entre cohérence et disponibilité.
- Il faut de l’observabilité (journaux, métriques, traces), de l’automatisation et une équipe qui sait l’exploiter.
- La loi de Conway : l’architecture d’un système finit par copier l’organisation des équipes qui le font. Un découpage en services qui ignore les équipes ne tient pas.

D’où le conseil courant : commencer par un monolithe modulaire aux frontières nettes, puis extraire un service quand une raison mesurable l’impose.

### Documenter l’architecture

- **Modèle C4** : quatre niveaux de zoom, Contexte (le système et ses utilisateurs), Conteneurs (applications et bases), Composants, Code. Les deux premiers suffisent souvent.
- **ADR (Architecture Decision Record)** : une page par décision, stockée dans le dépôt, avec contexte, décision, conséquences et statut. On ne la modifie pas : on la remplace par une nouvelle.

```markdown
# ADR-003 : monolithe modulaire pour l'API de réservation

Statut : acceptée

## Contexte
Équipe de 3 personnes, délai de 3 mois, charge prévue inférieure à 50 requêtes par seconde.

## Décision
Un seul déploiement, avec les modules `reservations`, `paiements` et `notifications` séparés par des interfaces.

## Conséquences
Déploiement et tests simples. Si `paiements` doit monter en charge seul, on l'extraira en service (ADR à écrire).
```

### Autres principes utiles

- Les douze facteurs (Twelve-Factor App) pour les applications déployées dans le cloud : configuration dans l’environnement, processus sans état, journaux sur la sortie standard.
- Les frontières se choisissent le long des changements : ce qui change ensemble reste ensemble.

### Erreurs fréquentes

- Choisir les microservices pour un produit sans utilisateurs : on obtient un monolithe distribué, plus lent à développer et plus fragile.
- Une architecture jamais écrite, qui n’existe que dans la tête d’une personne.
- Optimiser une qualité que personne n’a demandée.

### Exercices

1. Écris trois scénarios de qualité mesurables pour une application de paiement mobile.
2. Rédige un ADR comparant monolithe modulaire et microservices pour ton projet.
3. Dessine les niveaux Contexte et Conteneurs du modèle C4 pour ton projet fil rouge.
4. Transforme un petit script de ton choix en architecture hexagonale : domaine pur, un adaptateur web, un adaptateur de stockage.

## Module 5 : développement web, front-end, back-end, full-stack

Une application web est une conversation HTTP entre un navigateur et un serveur, et le niveau avancé consiste à maîtriser cette conversation, ses risques et ses coûts. Ce module couvre Web Development, Front-End Web Development, Back-End Web Development, Full-Stack Web Development et Web Applications.

### Niveau 1 · Les bases : comment fonctionne le web

**Client et serveur.** Quand tu tapes une adresse dans ton navigateur, ton navigateur (le **client**) envoie une demande à un ordinateur distant (le **serveur**), qui renvoie une réponse : une page, une image, des données. C’est un client qui commande et un serveur qui sert, comme au restaurant.

**Lire une adresse (URL).** Dans `https://exemple.sn/salles?jour=lundi` :

- `https` est le protocole (la langue de la conversation, avec chiffrement) ;
- `exemple.sn` est le serveur à joindre ;
- `/salles` est la ressource demandée ;
- `?jour=lundi` est un paramètre qui précise la demande.

**HTTP, la conversation.** Le navigateur envoie une *requête* avec une **méthode** : `GET` pour lire, `POST` pour envoyer des informations. Le serveur répond avec un **code** : `200` tout va bien, `404` introuvable, `500` erreur côté serveur.

**Les trois langages de la page.**

- **HTML** : le squelette (titres, paragraphes, boutons, formulaires).
- **CSS** : l’apparence (couleurs, tailles, disposition).
- **JavaScript** : le comportement (réagir à un clic, charger des données).

**Front-end, back-end, full-stack.** Le **front-end** est la vitrine, ce que l’utilisateur voit dans son navigateur. Le **back-end** est l’arrière-boutique : le serveur, les règles métier, la base de données. Un développeur **full-stack** sait travailler sur les deux.

**Site ou application web ?** Un site se lit (un article). Une application web se manipule : tu te connectes, tu réserves, tu modifies. La seconde demande presque toujours un back-end.

**JSON et API.** Un back-end propose des adresses qui renvoient des données plutôt que des pages. Ces données ont souvent le format **JSON**, un texte lisible : `{"nom": "A1", "places": 30}`. L’ensemble de ces adresses s’appelle une **API** : la porte d’entrée par laquelle un programme (ta page web, une application mobile) parle au serveur.

**Ta première page.** Enregistre ce texte dans un fichier `index.html`, puis ouvre-le en double-cliquant dessus :

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Ma première page</title>
  <style>
    body { font-family: sans-serif; margin: 2rem; }
    button { padding: 0.5rem 1rem; }
  </style>
</head>
<body>
  <h1>Bonjour</h1>
  <p id="message">Clique sur le bouton.</p>
  <button id="bouton">Dis bonjour</button>
  <script>
    document.querySelector("#bouton").addEventListener("click", () => {
      document.querySelector("#message").textContent = "Bonjour le monde !";
    });
  </script>
</body>
</html>
```

Le bloc `<style>` est du CSS, le bloc `<script>` du JavaScript, le reste du HTML. Change le texte, la couleur du fond (`background: lightyellow;` dans `body`), puis actualise la page pour voir l’effet.

**À toi.** Ajoute un deuxième bouton qui remplace le message par “Au revoir”.

### Niveau 2 · Pratique guidée : une API et une page qui lui parle

**Étape 1 : créer l’API.** Dans ton dossier de projet, avec ton environnement virtuel activé, installe les outils avec `pip install fastapi uvicorn`, puis crée `main.py` :

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
# Autorise la page locale à appeler l'API : réservé au développement local
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"])

SALLES = [
    {"nom": "A1", "places": 30},
    {"nom": "B2", "places": 60},
]


@app.get("/salles")
def liste_salles():
    return SALLES
```

**Étape 2 : la lancer.** Tape `uvicorn main:app --reload` puis ouvre `http://127.0.0.1:8000/salles` dans le navigateur : tu vois le JSON. Ouvre aussi `http://127.0.0.1:8000/docs` : FastAPI génère la documentation interactive de ton API.

**Étape 3 : la page qui affiche les salles.** Enregistre `salles.html`, API lancée, puis ouvre-le dans le navigateur :

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Salles</title>
</head>
<body>
  <h1>Salles disponibles</h1>
  <ul id="liste"></ul>
  <script>
    fetch("http://127.0.0.1:8000/salles")
      .then((reponse) => reponse.json())
      .then((salles) => {
        const liste = document.querySelector("#liste");
        for (const salle of salles) {
          const li = document.createElement("li");
          li.textContent = `${salle.nom} : ${salle.places} places`;
          liste.appendChild(li);
        }
      });
  </script>
</body>
</html>
```

**Étape 4 : observer la conversation.** Dans le navigateur, appuie sur `F12`, ouvre l’onglet **Réseau** (Network) et recharge la page : tu vois la requête `GET /salles`, son code `200` et sa réponse JSON. Tu observes en direct ce que le niveau 1 décrivait.

**Exercices.**

1. Ajoute une salle “C3” de 20 places et recharge : la page l’affiche sans que tu touches au HTML.
2. Ajoute une route `GET /salles/{nom}` qui renvoie une salle, ou le code 404 si elle n’existe pas (`raise HTTPException(status_code=404)` après `from fastapi import HTTPException`).
3. Teste dans le navigateur l’adresse d’une salle qui n’existe pas et repère le code d’erreur dans l’onglet Réseau.

### Niveau 3 · Avancé

Les sections suivantes approfondissent HTTP, REST, la sécurité, le front-end, le back-end, le full-stack et les types d’applications web.

### Web Development : HTTP, REST et sécurité

**HTTP.** Une requête contient une méthode, une URL, des en-têtes et parfois un corps ; la réponse contient un code d’état, des en-têtes et un corps. Le protocole est sans état : chaque requête doit porter ce qu’il faut pour être comprise.

| Méthode | Usage | Sûre | Idempotente |
| --- | --- | --- | --- |
| GET | Lire une ressource | Oui | Oui |
| POST | Créer ou déclencher un traitement | Non | Non |
| PUT | Remplacer une ressource | Non | Oui |
| PATCH | Modifier une partie | Non | Pas garanti |
| DELETE | Supprimer | Non | Oui |

Familles de codes : 2xx succès (200, 201 créé, 204 sans contenu), 3xx redirection (301, 304 non modifié), 4xx erreur du client (400, 401 non authentifié, 403 interdit, 404, 409 conflit, 422, 429 trop de requêtes), 5xx erreur du serveur (500, 502, 503).

**En-têtes à connaître.** `Content-Type`, `Authorization`, `Cache-Control` et `ETag` (mise en cache et requêtes conditionnelles), `Set-Cookie`, `Origin` et `Access-Control-Allow-Origin` (CORS : le navigateur n’autorise une page à lire une réponse d’une autre origine que si le serveur le dit).

**REST.** Des ressources identifiées par des URL au pluriel (`/reservations/42`), manipulées avec les méthodes HTTP, représentées en JSON, sans état de session côté serveur. Pour une liste, on prévoit pagination, filtres et tri dès le début. Une API publique se versionne.

**Sécurité (OWASP Top 10).** Les risques que tout développeur web doit savoir prévenir :

- *Injection SQL* : requêtes paramétrées, jamais de concaténation de chaînes.
- *XSS* : échapper ou écrire avec `textContent`, jamais `innerHTML` avec des données utilisateur ; politique `Content-Security-Policy`.
- *CSRF* : cookies `SameSite`, jeton anti-CSRF pour les actions qui modifient l’état.
- *Contrôle d’accès défaillant* : vérifier côté serveur que l’utilisateur a le droit d’agir sur *cette* ressource (éviter qu’il change `/orders/42` en `/orders/43`).
- *Mots de passe* : stockés avec un algorithme lent dédié (argon2, bcrypt), jamais en clair ni avec un simple hachage rapide.
- *Cookies de session* : `HttpOnly`, `Secure`, `SameSite`. HTTPS partout.

### Front-End Web Development

- **HTML sémantique et accessibilité.** Les bonnes balises (`header`, `nav`, `main`, `button`, `label`) donnent gratuitement la navigation au clavier et la compatibilité avec les lecteurs d’écran. ARIA ne vient qu’en dernier recours. Contraste suffisant, textes alternatifs, focus visible.
- **CSS.** La cascade et la spécificité expliquent pourquoi une règle gagne. Flexbox pour une dimension, Grid pour deux, variables CSS pour les thèmes, requêtes de médias pour le responsive, approche *mobile first*.
- **JavaScript.** Le DOM et ses événements (délégation d’événements : un seul écouteur sur le parent pour une liste), modules ES, `fetch` avec `async/await`, gestion d’erreur réseau et états de chargement.
- **Performance.** Les Core Web Vitals mesurent l’expérience : LCP (affichage du plus gros élément), INP (réactivité aux interactions), CLS (stabilité visuelle). On réduit le JavaScript livré, on compresse et dimensionne les images, on met en cache.
- **État.** Distinguer l’état local d’un composant, l’état partagé de l’interface et les données du serveur, qui se gèrent avec du cache et de la revalidation. Les frameworks (React vu dans le cours 5 du certificat) organisent cela en composants.

Exemple de formulaire accessible, avec gestion d’erreur et sans injection HTML :

```html
<form id="booking">
  <label for="room">Salle</label>
  <input id="room" name="room" required>
  <label for="seats">Places</label>
  <input id="seats" name="seats" type="number" min="1" max="200" required>
  <button type="submit">Réserver</button>
  <p id="status" role="status"></p>
</form>
<script type="module">
  const form = document.querySelector("#booking");
  const status = document.querySelector("#status");

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const data = Object.fromEntries(new FormData(form));
    data.seats = Number(data.seats);
    try {
      const res = await fetch("/reservations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const created = await res.json();
      status.textContent = `Réservation n°${created.id} confirmée`;
    } catch (err) {
      status.textContent = "Échec de la réservation, réessaie.";
    }
  });
</script>
```

### Back-End Web Development

- **Structure en couches.** Routes (HTTP uniquement), services (règles métier), dépôts (accès aux données). Les règles métier ne doivent pas connaître HTTP.
- **Validation à la frontière.** Toute donnée entrante est validée et typée avant d’entrer dans le code métier (Pydantic en Python).
- **Authentification et autorisation.** Authentification : qui es-tu. Autorisation : as-tu le droit. Sessions côté serveur (révocables facilement) ou jetons signés de type JWT (sans état, mais difficiles à révoquer) : chaque choix a un coût.
- **Bases de données.** Transactions et propriétés ACID, index (un index accélère la lecture et ralentit l’écriture), migrations de schéma versionnées. Le problème N+1 (une requête par ligne au lieu d’une jointure) est la première cause de lenteur.
- **Robustesse.** Pagination, limitation de débit, délais d’attente, clés d’idempotence pour les paiements, journaux structurés avec un identifiant de requête.

Petite API avec FastAPI (`pip install fastapi uvicorn httpx`, lancement `uvicorn main:app --reload`) et son test :

```python
from fastapi import FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()
_db: dict[int, dict] = {}


class ReservationIn(BaseModel):
    room: str = Field(min_length=1, max_length=50)
    seats: int = Field(gt=0, le=200)


class ReservationOut(ReservationIn):
    id: int


@app.post("/reservations", response_model=ReservationOut,
          status_code=status.HTTP_201_CREATED)
def create(r: ReservationIn):
    new_id = len(_db) + 1
    _db[new_id] = {"id": new_id, **r.model_dump()}
    return _db[new_id]


@app.get("/reservations/{rid}", response_model=ReservationOut)
def read(rid: int):
    if rid not in _db:
        raise HTTPException(status_code=404, detail="not found")
    return _db[rid]


client = TestClient(app)


def test_create_then_read():
    r = client.post("/reservations", json={"room": "A1", "seats": 4})
    assert r.status_code == 201
    assert client.get(f"/reservations/{r.json()['id']}").json()["room"] == "A1"
    assert client.post("/reservations", json={"room": "A1", "seats": 0}).status_code == 422
```

### Full-Stack Web Development

Le full-stack ne consiste pas à tout faire seul mais à comprendre assez chaque couche pour que l’ensemble tienne :

- **Contrat d’API.** Le front et le back s’accordent sur un contrat (OpenAPI, généré automatiquement par FastAPI sur `/docs`). On le change avec précaution, car deux déploiements doivent rester compatibles.
- **Validation des deux côtés.** Celle du navigateur sert à l’ergonomie, celle du serveur à la sécurité : on ne se fie jamais à la première.
- **Un scénario de bout en bout.** Par exemple : connexion, création, lecture, déconnexion. On le teste de l’interface à la base de données avec un petit nombre de tests de bout en bout.
- **Environnements.** Développement, test, production, avec la configuration et les secrets hors du code.

### Web Applications

| Modèle | Principe | Avantage | Limite |
| --- | --- | --- | --- |
| Multi-pages (rendu serveur) | Le serveur renvoie du HTML à chaque page | Simple, bon référencement | Moins fluide |
| SPA | Une page qui charge des données par API | Interface très réactive | Premier chargement lourd |
| SSR / SSG | HTML pré-rendu à la demande ou à la construction, puis activé en JavaScript | Rapidité perçue et référencement | Plus de complexité d’outillage |
| PWA | Application web installable, fonctionnant hors ligne | Expérience proche du mobile natif | Contraintes de cache et de mise à jour |

Pour qu’une application tienne la charge : serveurs sans état derrière un répartiteur de charge, cache (navigateur, CDN, serveur), base de données indexée, tâches lentes envoyées dans une file. Pour l’exploiter : journaux, métriques, alertes, sauvegardes testées.

### Erreurs fréquentes

- Faire confiance aux données du navigateur (champs cachés, prix envoyés par le client).
- Renvoyer 200 avec un message d’erreur dans le corps.
- Charger des centaines de lignes sans pagination.
- Placer un secret (clé d’API) dans le code JavaScript livré au navigateur.

### Exercices

1. Avec les outils réseau du navigateur, observe une page de ton choix : liste les méthodes, les codes, les en-têtes de cache et les cookies, et explique chacun.
2. Reproduis l’API de réservation ci-dessus, ajoute `GET /reservations` avec pagination, `DELETE` et une authentification par jeton.
3. Branche le formulaire HTML sur l’API (même origine, puis origines différentes avec CORS) et mesure le LCP avec Lighthouse.
4. Teste volontairement une injection SQL sur une requête concaténée puis corrige-la avec des paramètres.

## Module 6 : outils, IDE et environnement de développement

Un environnement reproductible et des outils maîtrisés font gagner plus de temps que n’importe quelle astuce de code : n’importe qui doit pouvoir cloner le dépôt et tout lancer en deux commandes. Ce module couvre Software Development Tools, Integrated Development Environments et Development Environment.

### Niveau 1 · Les bases : ton atelier de développeur

**Git, la machine à remonter le temps.** Tu as déjà sauvegardé “rapport\_v1”, “rapport\_v2”, “rapport\_final”, “rapport\_final\_vraiment”. Git fait cela proprement : il garde chaque étape de ton projet, te dit ce qui a changé entre deux étapes et te permet de revenir en arrière. Quatre mots à connaître :

- un **dépôt** (*repository*) : le dossier de ton projet dont Git suit l’historique ;
- un **commit** : une photo du projet à un instant, avec un message qui dit ce qui a changé ;
- une **branche** : une ligne de travail parallèle, pour essayer une idée sans risquer le reste ;
- un **push** : envoyer tes commits vers un dépôt en ligne.

**GitHub n’est pas Git.** Git est l’outil installé sur ton ordinateur ; GitHub est un site qui héberge des dépôts Git en ligne, pour les sauvegarder, les partager et travailler à plusieurs.

**Les cinq commandes de tous les jours.**

| Commande | Ce qu’elle fait |
| --- | --- |
| `git status` | Montre ce qui a changé depuis la dernière photo |
| `git add .` | Choisit les changements à mettre dans la prochaine photo |
| `git commit -m "message"` | Prend la photo, avec son message |
| `git log --oneline` | Affiche l’historique des photos |
| `git push` | Envoie les photos vers GitHub |

**L’IDE, ton atelier.** Un IDE (*Integrated Development Environment*, environnement de développement intégré) réunit au même endroit l’éditeur de code, le terminal, le lancement des programmes et le débogage. VS Code en est un. Repère ses zones : l’explorateur de fichiers à gauche, l’éditeur au centre, le terminal en bas, le panneau des extensions et celui du débogage dans la barre latérale.

**L’environnement de développement, ton établi.** C’est tout ce qui est installé sur ta machine pour travailler : la version de Python, les bibliothèques, l’éditeur. Si deux projets ont besoin de versions différentes d’une même bibliothèque, ils se gênent. La solution est l’**environnement virtuel** : une boîte fermée par projet, où l’on installe uniquement ce dont ce projet a besoin.

**Le fichier `.gitignore`.** Il liste ce que Git ne doit pas sauvegarder : l’environnement virtuel, les fichiers générés, et surtout les secrets (mots de passe, clés).

**À toi.** Explique avec tes mots la différence entre Git et GitHub, puis entre un commit et un push.

### Niveau 2 · Pratique guidée : un dépôt propre et reproductible

**Étape 1 : créer le dossier et son environnement virtuel.**

```bash
mkdir ibm-cours1-env
cd ibm-cours1-env
python3 -m venv .venv
```

**Étape 2 : active l’environnement.** Tape `source .venv/bin/activate`. Le prompt affiche maintenant `(.venv)` : tout ce que tu installes avec `pip` reste dans ce dossier. Pour en sortir, tape `deactivate`.

**Étape 3 : installer un outil et noter les dépendances.**

```bash
pip install pytest
pip freeze > requirements.txt
```

Le fichier `requirements.txt` liste les bibliothèques du projet : quelqu’un d’autre pourra les réinstaller avec `pip install -r requirements.txt`.

**Étape 4 : écrire le `.gitignore`.** Crée un fichier `.gitignore` contenant :

```text
.venv/
__pycache__/
.env
```

**Étape 5 : premier commit.**

```bash
git init
git status
git add .
git status
git commit -m "chore: environnement de départ"
```

Compare les deux `git status` : le premier montre des fichiers “non suivis”, le second des fichiers “prêts à être enregistrés”. Remarque que `.venv` n’apparaît jamais.

**Étape 6 : apprivoiser VS Code.** Ouvre le dossier (menu Fichier, puis Ouvrir le dossier). Appuie sur `Ctrl+Maj+P`, tape “Python: Select Interpreter” et choisis celui du dossier `.venv`. Crée un fichier `calcul.py` :

```python
def total(prix, quantite):
    return prix * quantite


resultat = total(250, 4)
print(resultat)
```

Pour **déboguer** : clique dans la marge à gauche du numéro de la ligne `resultat = total(250, 4)` (un point rouge apparaît), puis appuie sur `F5`. Le programme s’arrête sur cette ligne. `F10` passe à la ligne suivante, `F11` entre dans la fonction, et le panneau **Variables** montre les valeurs à chaque pas. Déboguer remplace avantageusement une dizaine de `print`.

**Étape 7 : un README de cinq lignes.** Crée `README.md` qui dit comment lancer le projet : cloner, créer l’environnement, l’activer, installer `requirements.txt`, lancer `pytest`.

**Exercices.**

1. Clone ton dépôt GitHub dans un autre dossier avec `git clone`, puis suis uniquement ton README pour relancer les tests. S’il manque une étape, corrige le README.
2. Crée une branche d’essai : `git switch -c essai`, modifie un fichier, fais un commit, reviens avec `git switch main` et fusionne avec `git merge essai`.
3. Débogue une fonction à toi en posant un point d’arrêt et observe les variables pas à pas.

### Niveau 3 · Avancé

Les sections suivantes approfondissent Git, les IDE et la reproductibilité de l’environnement.

### Software Development Tools

Les outils d’une équipe forment une chaîne : suivi des tâches, contrôle de version, revue, intégration continue, livraison.

- **Git au-delà de `add` et `commit`.** Le dossier `.git` est une base d’objets (commits, arbres, blobs) et les branches ne sont que des pointeurs. Cela explique pourquoi presque rien n’est jamais perdu.

| Besoin | Commande |
| --- | --- |
| Créer une branche de travail | `git switch -c feature/reservations` |
| Voir l’historique en graphe | `git log --oneline --graph --decorate --all` |
| Nettoyer l’historique avant une PR (squash, reformulation) | `git rebase -i HEAD~4` |
| Mettre de côté un travail en cours | `git stash push -m "wip formulaire"` |
| Retrouver le commit qui a introduit un bug | `git bisect start`, `git bisect bad`, `git bisect good v1.0`, puis `good` ou `bad` jusqu’au coupable |
| Récupérer un commit “perdu” après une erreur | `git reflog` puis `git switch -c rescue <sha>` |
| Reprendre un seul commit d’une autre branche | `git cherry-pick <sha>` |
| Annuler un commit déjà publié | `git revert <sha>` (jamais de réécriture d’historique partagé) |

- **Messages de commit.** Le format *Conventional Commits* (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`) rend l’historique lisible et permet de générer un journal des changements.
- **Stratégie de branches.** Branches courtes fusionnées dans `main` plusieurs fois par jour (trunk-based), ou GitFlow si on maintient plusieurs versions en parallèle. La première se marie mieux avec l’intégration continue.
- **Revue et automatisation.** Pull requests, règles de protection de `main` (tests verts obligatoires, une approbation), CI avec GitHub Actions, dépôt de dépendances vérifiées automatiquement.
- **Gestion des dépendances.** Un fichier de version minimale (`pyproject.toml`) et idéalement un fichier verrou, des mises à jour régulières, un contrôle des vulnérabilités connues (`pip-audit`).
- **Suivi.** Issues avec critères d’acceptation, étiquettes, jalons ; un tableau Kanban ou Scrum lié au dépôt.

### Integrated Development Environments (IDE)

Un IDE réunit éditeur, exécution, débogage, tests et Git. Les fonctions qui changent le quotidien (VS Code ou PyCharm) :

- **Débogueur graphique.** Points d’arrêt, points d’arrêt conditionnels (“s’arrêter seulement si `seats == 0`”), inspection des variables, pile d’appels, expressions à surveiller, débogage d’un test précis ou d’un processus distant.
- **Refactoring assisté.** Renommer un symbole dans tout le projet, extraire une fonction, déplacer un module, en s’appuyant sur l’analyse du code plutôt que sur la recherche de texte.
- **Navigation.** Aller à la définition, trouver les usages, hiérarchie des appels, recherche partout.
- **Explorateur de tests.** Lancer et déboguer un test en un clic, voir la couverture dans la marge.
- **Tâches et extensions.** Associer une commande (`make test`) à un raccourci ; ajouter Python, Ruff, Docker, GitLens, un client HTTP.
- **Environnements distants.** Développer dans WSL, un conteneur (Dev Containers) ou une machine distante, tout en gardant l’interface locale.
- **Raccourcis maîtrisés.** Palette de commandes, multi-curseurs, sélection de l’occurrence suivante, déplacement de ligne : quelques raccourcis appris valent des heures sur l’année.

### Development Environment

Objectif : un environnement **reproductible**, proche de la production, documenté par le dépôt lui-même.

- Une version de Python fixée, un environnement virtuel par projet, les dépendances déclarées dans `pyproject.toml`.
- La configuration et les secrets dans des variables d’environnement : un fichier `.env` jamais versionné (dans `.gitignore`) et un `.env.example` qui liste les variables attendues.
- Une porte d’entrée unique pour les tâches courantes (`make`, `just` ou des scripts) afin que personne ne retienne de longues commandes.
- Sous Linux, tu es déjà proche de la production ; un conteneur (`Dockerfile`, Dev Container) pousse l’idée plus loin.
- La parité développement et production : mêmes versions, même type de base de données, plutôt que SQLite en local et PostgreSQL en production.

```toml
# pyproject.toml
[project]
name = "ibm-cours1"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["fastapi", "uvicorn"]

[project.optional-dependencies]
dev = ["pytest", "pytest-cov", "ruff", "mypy", "httpx", "pre-commit"]

[tool.ruff]
line-length = 100

[tool.pytest.ini_options]
addopts = "-q"
```

```make
.PHONY: setup test lint run

setup:
	python3 -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"

test:
	pytest --cov=src

lint:
	ruff check . && ruff format --check . && mypy src

run:
	uvicorn src.main:app --reload
```

Le critère de réussite : un nouveau venu fait `git clone`, `make setup`, `make test` et obtient des tests verts sans te poser de question.

### Erreurs fréquentes

- Installer les paquets dans le Python du système au lieu d’un environnement virtuel.
- Versionner un `.env` avec des secrets ; un secret publié est à considérer comme compromis, même supprimé ensuite.
- Utiliser `git push --force` sur une branche partagée.
- “Ça marche chez moi” : l’environnement n’est pas décrit dans le dépôt.

### Exercices

1. Crée un dépôt avec `pyproject.toml`, `Makefile`, `.gitignore`, `.env.example` et un README qui tient en cinq lignes de commandes ; fais-le tester par un camarade sur sa machine.
2. Introduis volontairement un bug dans un commit au milieu de dix, puis retrouve-le avec `git bisect`.
3. Fais une erreur de `git reset --hard`, puis récupère ton travail avec `git reflog`.
4. Dans ton IDE, débogue un test avec un point d’arrêt conditionnel, puis renomme une fonction dans tout le projet avec le refactoring assisté.

## Module 7 : déploiement d’applications

Déployer doit être un acte banal, automatique et réversible : une équipe qui redoute ses mises en production livre rarement et livre gros, ce qui augmente le risque. Ce module couvre la compétence Application Deployment.

### Niveau 1 · Les bases : mettre une application en ligne

**Déployer, c’est quoi ?** Pour l’instant, ton application ne tourne que sur ton ordinateur. Déployer, c’est la mettre sur un serveur accessible par d’autres personnes. On ne laisse pas son ordinateur personnel jouer ce rôle : il s’éteint, change de réseau et expose tes fichiers.

**Trois environnements.** Une équipe sérieuse ne passe pas directement de son poste aux vrais utilisateurs :

- **Développement** : ton ordinateur, où tu écris et essaies ;
- **Préproduction** (ou test) : une répétition générale, la plus proche possible du vrai spectacle ;
- **Production** : le vrai spectacle, avec les vrais utilisateurs.

**“Chez moi, ça marche.”** C’est la phrase la plus redoutée en informatique : le programme fonctionne sur ton ordinateur mais plante ailleurs, parce que la version de Python ou une bibliothèque diffère. La solution est le **conteneur**. Image : un conteneur maritime. Quel que soit le bateau ou le camion, la boîte est la même et son contenu aussi. Un conteneur emporte l’application avec tout ce dont elle a besoin. Docker est l’outil le plus répandu.

Une **image** est la recette ou le modèle ; un **conteneur** est une instance de cette image qui tourne, comme une classe et un objet.

**CI/CD, la chaîne de montage.** À chaque commit, un robot fait le travail de vérification à ta place : récupérer le code, lancer les tests, signaler un échec. C’est l’**intégration continue** (CI). La **livraison continue** (CD) pousse ensuite automatiquement la version validée vers un environnement. Le bénéfice : une erreur se découvre en quelques minutes, et mettre en ligne devient un geste banal.

**Configuration et secrets.** Les mots de passe et les clés ne vont jamais dans le code ni dans Git : on les fournit à l’application par des variables d’environnement.

**Vérifier après la mise en ligne.** On prévoit une adresse de contrôle (par exemple `/health`) qui répond “ok” quand l’application fonctionne.

**À toi.** Explique avec tes mots la différence entre une image et un conteneur, puis cite deux bénéfices de la CI.

### Niveau 2 · Pratique guidée : conteneuriser l’API et automatiser les tests

Tu reprends l’API `main.py` du module 5.

**Étape 1 : ajouter une adresse de contrôle.** Dans `main.py`, ajoute :

```python
@app.get("/health")
def health():
    return {"status": "ok"}
```

**Étape 2 : écrire son test.** Crée `test_main.py` (installe d’abord `pip install httpx`, puis `pip freeze > requirements.txt`) :

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}
```

Lance `pytest` : le test passe.

**Étape 3 : écrire le Dockerfile.** Il décrit, ligne par ligne, comment fabriquer l’image. Crée un fichier nommé `Dockerfile` (sans extension) :

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Lecture : partir d’une image Python légère, travailler dans `/app`, installer les dépendances, copier le code, puis démarrer le serveur. Crée aussi `.dockerignore` avec les lignes `.venv`, `.git` et `.env` pour qu’ils n’entrent jamais dans l’image.

**Étape 4 : construire et lancer.** Installe Docker Engine en suivant la page docs.docker.com/engine/install pour ta distribution, puis ajoute ton utilisateur au groupe docker avec `sudo usermod -aG docker $USER` et déconnecte-toi puis reconnecte-toi. Ensuite :

```bash
docker build -t salles-api .
docker run -p 8000:8000 salles-api
```

Ouvre `http://127.0.0.1:8000/health` : tu obtiens `{"status":"ok"}`, cette fois depuis un conteneur.

**Étape 5 : faire tester par un robot.** Crée le fichier `.github/workflows/tests.yml` :

```yaml
name: tests
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest
```

Fais un commit et un push, puis ouvre l’onglet **Actions** de ton dépôt GitHub : une coche verte indique que les tests passent.

**Étape 6 : provoquer un échec volontaire.** Casse le test (remplace `"ok"` par `"ko"`), pousse, et observe la croix rouge. Corrige, pousse de nouveau. Tu viens de vivre la boucle de la CI.

**Étape 7 : la mettre en ligne.** Les démarches suivent le même schéma chez la plupart des plateformes d’hébergement (PaaS) : créer un compte, connecter ton dépôt GitHub, indiquer la commande de démarrage (`uvicorn main:app --host 0.0.0.0 --port $PORT`), renseigner les variables d’environnement, puis ouvrir l’adresse publique donnée. Les offres gratuites et leurs conditions changent régulièrement : vérifie-les sur le site de la plateforme avant de choisir.

**Exercices.**

1. Ajoute une route `GET /version` qui renvoie `{"version": "0.1.0"}`, avec son test, et observe la CI.
2. Vérifie que ton image Docker ne contient pas ton fichier `.env`.
3. Écris en cinq lignes ce que tu ferais si une nouvelle version, une fois en ligne, ne répondait plus : comment le détecter, comment revenir à la version précédente.

### Niveau 3 · Avancé

Les sections suivantes approfondissent les pipelines, les stratégies de mise en production, les migrations de base de données et le retour arrière.

### Le pipeline de livraison

Un pipeline transforme un commit en logiciel en production, avec des contrôles automatiques à chaque étape.

1. **Construction** : installer les dépendances, compiler ou empaqueter, produire un *artefact* (une image de conteneur, par exemple) identifié par la version du commit.
2. **Vérification** : lint, types, tests unitaires puis d’intégration, analyse de sécurité des dépendances.
3. **Publication** : envoyer l’artefact dans un registre.
4. **Déploiement en préproduction** : lancer les tests de fumée (l’application démarre, `/health` répond).
5. **Déploiement en production**, automatique (livraison continue : *continuous deployment*) ou après une approbation (*continuous delivery*).
6. **Observation** : surveiller erreurs, latence et saturation après la mise en production.

Règle d’or : on construit **une seule fois** et on déploie le même artefact dans tous les environnements ; seule la configuration change. Reconstruire pour chaque environnement permet à un test de passer sur un artefact que personne ne livrera.

*Diagram: Un seul artefact traverse le pipeline, de la construction à la production (pipeline de livraison · 5 étapes, 1 boucle d’échec)*

Un échec de vérification renvoie à l’auteur du commit ; seul un artefact vérifié avance vers la production.

### Stratégies de mise en production

| Stratégie | Principe | Avantage | Limite |
| --- | --- | --- | --- |
| Recréation | On arrête l’ancienne version puis on démarre la nouvelle | Simple | Interruption de service |
| Rolling update | On remplace les instances par vagues | Pas d’interruption | Deux versions coexistent un moment |
| Blue-green | Deux environnements identiques ; on bascule le trafic d’un coup | Retour arrière immédiat | Double infrastructure |
| Canary | La nouvelle version reçoit d’abord 1 à 5 % du trafic | Risque limité, mesure en conditions réelles | Supervision indispensable |
| Feature flag | Le code est déployé mais la fonction activée séparément | Déployer n’est plus lancer | Dette si les drapeaux restent |

**Bases de données.** Les migrations sont le point dangereux. Pour changer un schéma sans interruption, on applique *étendre puis contracter* : ajouter la nouvelle colonne (nullable), déployer un code qui écrit dans les deux, copier les anciennes données, basculer la lecture, et seulement plus tard supprimer l’ancienne colonne. Chaque étape reste compatible avec la version précédente du code, ce qui rend le retour arrière possible.

**Retour arrière.** On prévoit de redéployer l’artefact précédent en une commande ; on s’entraîne avant d’en avoir besoin.

### Conteneuriser et intégrer en continu

Un conteneur emporte l’application et ses dépendances : il s’exécute pareil partout. Exemple minimal pour l’API du module 5 :

```dockerfile
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src ./src
RUN useradd --create-home appuser
USER appuser
EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Bonnes pratiques : image de base étroite et épinglée, copie des dépendances avant le code (meilleur usage du cache), utilisateur sans privilèges, un fichier `.dockerignore` (`.git`, `.venv`, `.env`), aucun secret dans l’image. Commandes : `docker build -t reservations:0.1 .` puis `docker run -p 8000:8000 --env-file .env reservations:0.1`.

Un point de contrôle de santé permet à la plateforme de savoir si une instance est prête :

```python
@app.get("/health")
def health():
    return {"status": "ok"}
```

Pipeline d’intégration continue avec GitHub Actions, dans `.github/workflows/ci.yml` :

```yaml
name: ci
on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -e ".[dev]"
      - run: ruff check . && ruff format --check .
      - run: mypy src
      - run: pytest --cov=src
```

### Où déployer

- **Plateforme gérée (PaaS).** On fournit le code ou l’image, la plateforme gère serveurs, certificats et redimensionnement. Le plus rapide pour démarrer.
- **Serveur virtuel.** Contrôle total (proxy inverse comme Nginx, certificats HTTPS, mises à jour de sécurité) mais tout est à ta charge.
- **Conteneurs orchestrés (Kubernetes, OpenShift).** Pour de nombreux services et une montée en charge automatique : sujet des cours 8 et 9 du certificat.
- **Serverless.** Fonctions à la demande, pour des charges irrégulières.

Quel que soit le choix : HTTPS obligatoire, secrets dans le gestionnaire de la plateforme, journaux centralisés, alerte sur le taux d’erreur, sauvegardes de la base testées par une restauration réelle.

### Erreurs fréquentes

- Déployer à la main par SSH en modifiant des fichiers sur le serveur : personne ne sait ensuite ce qui tourne.
- Une migration qui supprime une colonne encore lue par la version en production.
- Ne pas vérifier après le déploiement : un déploiement n’est réussi que si les indicateurs restent bons.
- Stocker un secret dans l’image Docker ou dans le dépôt.

### Exercices

1. Conteneurise l’API de réservation, lance-la avec `docker run` et vérifie `/health`.
2. Ajoute le workflow GitHub Actions ci-dessus et fais échouer volontairement un test pour voir la fusion bloquée.
3. Décris par écrit, étape par étape, la migration qui renomme `seats` en `capacity` sans interruption.
4. Déploie l’application sur la plateforme de ton choix, puis simule un retour arrière vers la version précédente et chronomètre-le.

## Projet fil rouge et auto-évaluation

Le projet fil rouge mobilise les 20 compétences dans un seul dépôt : une application de réservation de salles, avec une API Python, une interface web et un déploiement automatisé. Il fournit les preuves que tu peux montrer dans ton portfolio GitHub.

### Cahier des charges

- Créer, consulter, modifier et annuler une réservation ; empêcher deux réservations de la même salle au même créneau.
- Authentification et deux rôles (utilisateur, administrateur).
- Interface web accessible, utilisable sur mobile.
- Exigences non fonctionnelles à écrire toi-même et à mesurer (par exemple 95 % des lectures sous 300 ms).

### Livrables par compétence

| Livrable | Compétences démontrées |
| --- | --- |
| Document d’exigences (fonctionnelles et non fonctionnelles) et Definition of Done | Software Engineering, SDLC, Software Development Methodologies |
| Tableau Kanban ou Scrum avec issues et jalons, historique de commits conventionnels | Software Development, Software Development Tools |
| Modules Python typés, testés, avec couverture mesurée | Programming Principles, Python Programming, Computer Programming Tools |
| Diagramme de classes et diagramme de séquence de la réservation | Software Design, Unified Modeling Language |
| Au moins deux patrons (par exemple Strategy pour les tarifs, Observer pour les notifications) avec justification | Software Design Patterns |
| Dossier `docs/adr` avec au moins trois ADR et un schéma C4 | Software Architecture |
| API REST documentée (OpenAPI) | Web Development, Back-End Web Development |
| Interface HTML, CSS et JavaScript, audit Lighthouse | Front-End Web Development, Web Applications |
| Scénario complet testé de bout en bout | Full-Stack Web Development |
| Dépôt reproductible : `pyproject.toml`, Makefile, pre-commit, configuration IDE | Development Environment, Integrated Development Environments |
| Image Docker, pipeline CI/CD, déploiement en ligne, retour arrière testé | Application Deployment |

### Grille d’auto-évaluation niveau avancé

Coche une compétence seulement si tu peux faire les trois choses : l’appliquer sans aide, l’expliquer à quelqu’un d’autre, et justifier un choix contraire à la pratique habituelle.

- [ ] Software Engineering : j’écris des exigences non fonctionnelles mesurables et je gère ma dette technique.
- [ ] Software Development Life Cycle : je choisis un modèle de cycle de vie en justifiant par les risques.
- [ ] Software Development : mes pull requests sont courtes, testées et relues.
- [ ] Software Development Methodologies : je calcule un temps de cycle avec la loi de Little et je sais quand Scrum ou Kanban convient.
- [ ] Programming Principles : je reconnais une violation de SOLID et je refactorise avec des tests.
- [ ] Python Programming : j’utilise générateurs, décorateurs, gestionnaires de contexte et typage statique.
- [ ] Computer Programming Tools : mon projet passe `ruff`, `mypy` et `pytest` automatiquement.
- [ ] Software Design : je mesure cohésion et couplage et je modélise un domaine (entités, objets-valeurs, agrégats).
- [ ] Unified Modeling Language : je dessine un diagramme de classes et de séquence utiles et lisibles.
- [ ] Software Design Patterns : j’applique Strategy, Observer et Repository et je sais quand ne pas les utiliser.
- [ ] Software Architecture : j’écris des scénarios de qualité et des ADR et je compare monolithe et microservices.
- [ ] Web Development : j’explique HTTP, CORS, les cookies et les failles de l’OWASP Top 10.
- [ ] Front-End Web Development : mes pages sont accessibles et mes Core Web Vitals mesurés.
- [ ] Back-End Web Development : mon API valide, authentifie, pagine et évite le problème N+1.
- [ ] Full-Stack Web Development : le contrat d’API est documenté et mon scénario de bout en bout est testé.
- [ ] Web Applications : je compare multi-pages, SPA, SSR et PWA selon le besoin.
- [ ] Software Development Tools : j’utilise `rebase -i`, `bisect` et `reflog` et ma CI protège `main`.
- [ ] Integrated Development Environments : je débogue avec des points d’arrêt conditionnels et je refactorise avec l’IDE.
- [ ] Development Environment : un inconnu lance mon projet en deux commandes.
- [ ] Application Deployment : je déploie un artefact unique, avec contrôle de santé et retour arrière chronométré.

### Pour aller plus loin

Après ce cours, le certificat enchaîne sur HTML/CSS/JavaScript (cours 2), Git (cours 3), JavaScript avancé (cours 4) et React (cours 5). Ce document te donne une base plus solide que le niveau débutant du cours pour les suivre. Dis-moi à quel module tu veux des exercices corrigés ou un quiz, et je les ajoute.
