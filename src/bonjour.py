nom = "Awa"
print("Bonjour", nom)

age = 21
taille = 1.75
prenom = "Awa"
majeur = age >= 18

notes = [12, 15.5, 9, 17]
etudiant = {"nom": "Awa", "groupe": 1}

if majeur:
    print(prenom, "est majeur(e)")
else:
    print(prenom, "est mineur(e)")

for note in notes:
    print("Note :", note)


def moyenne(valeurs: list[float]) -> float:
    return sum(valeurs) / len(valeurs)


print("Moyenne :", moyenne(notes))

for i in range(1, 11):
    print(f"7 x {i} = {i * 7}")
