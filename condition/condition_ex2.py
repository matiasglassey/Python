
# Année bissextile ou non ?

annee = int(input("Entrez une année :"))

if annee %4 == 0 and not annee %100 == 0:
    print(f"L'année {annee} est bissextile.")

elif annee %400 == 0:
    print(f"L'année {annee} est bissextile.")

else :
    print(f"L'année {annee} n'est pas bissextile.")