
# Demander à l'utilisateur de saisir un nombre entier
nombreEntier = int(input("Saisis un nombre entier : "))


# Afficher la table de multiplication de ce nombre, de 1 à 12.
for i in range(1, 13):
    print(f"{nombreEntier} x {i} = {nombreEntier * i}")