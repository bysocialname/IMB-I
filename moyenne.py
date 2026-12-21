def moyenne(notes):
    if not notes:
        raise ValueError("La liste de notes est vide")
    return sum(notes) / len(notes)

def note_max(notes):
    if not notes:
        raise ValueError("La liste de notes est vide")
    return max(notes)

def mention(moyenne):
    if moyenne < 0 or moyenne > 20:
        raise ValueError("La moyenne est comprise entre 0 et 20")

    if moyenne <= 10:
        return "Passable"
    elif moyenne <= 12:
        return "Assez bien"
    elif moyenne <= 16:
        return "Bien"
    else:
        return "Tres bien"
    
if __name__ == "__main__":
    print("La moyenne est :", moyenne([12, 19.5, 9, 17]))
    print("La note maximale est :", note_max([12, 15.5, 9, 17]))
    print("La mention est :", mention(moyenne([12, 19.5, 9, 17])))
