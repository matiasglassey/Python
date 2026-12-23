
# Demander à l'utilisateur un nombre n et calcule la somme des nombres de 1 à n.

n = int(input('Choisis un nombre : '))

somme = 0

for nombreChoisi in range(1, n + 1):
    somme = somme + nombreChoisi

print(f"la somme des nombres de 1 à {n} = {somme}")



