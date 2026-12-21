def moyenne(notes):
    if not notes:
        raise ValueError("La liste de notes est vide")
    return sum(notes) / len(notes)

def note_max(notes):
    if not notes:
        raise ValueError("La liste de notes est vide")
    return max(notes)

if __name__ == "__main__":
    print("La moyenne est :", moyenne([12, 15.5, 9, 17]))
    print("La note maximale est :", note_max([12, 15.5, 9, 17]))