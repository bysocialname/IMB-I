def moy(notes: list[float]) -> float:
    if not notes:
        raise ValueError("La liste de notes est vide")
    return sum(notes) / len(notes)


def note_max(notes: list[float]) -> float:
    if not notes:
        raise ValueError("La liste de notes est vide")
    return max(notes)


def mention(moy: float) -> str:
    if moy < 0 or moy > 20:
        raise ValueError("La moyenne est comprise entre 0 et 20")

    if moy <= 10:
        return "Passable"
    elif moy <= 12:
        return "Assez bien"
    elif moy <= 16:
        return "Bien"
    else:
        return "Tres bien"


if __name__ == "__main__":
    print(f"La moyenne est : {moy([12, 19.5, 9, 17])}")
    print(f"La note maximale est : {note_max([12, 15.5, 9, 17])}")
    print(f"La mention est : {mention(moy([12, 19.5, 9, 17]))}")
