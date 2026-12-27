import csv
from typing import Any


def data_reader(PATH: str, header: str = "valeur") -> Any:
    with open(PATH, "r", encoding="utf-8", newline="") as fichier:
        lecteur = csv.DictReader(fichier)
        for ligne in lecteur:
            texte = ligne[header].strip()
            if texte:
                yield float(texte)


def moyenne(generateur: Any) -> float:
    somme = 0.0
    counter = 0.0
    for number in generateur:
        somme += number
        counter += 1

    return somme / counter if counter > 0.0 else 0.0


if __name__ == "__main__":
    resultat = data_reader("donnees.csv")
    moy = moyenne(resultat)
    print(f"Moyenne : {moy:.2f}")
