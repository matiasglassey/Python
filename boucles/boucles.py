
# 2 types de boucles -> while, for

# break -> permet de quitter la boucle

# continue -> arrête l'itération en cours pour passer à la suivante

meteo = "Beau"
m2 = "id"


for i in range(8, 5, -2): # range est une fonction qui retourne une liste d'élément
    print(f"i = {i}")

drivers = ["LH", "2N", "JB", "VB", "MV"]

for driver in drivers:
    print(f"nom = {driver}")


# while meteo == "Beau":
  # print("Regarde comme il fait beau")