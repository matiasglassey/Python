
# Demander un nombre à l’utilisateur tant qu’il n’est pas positif et qu'il n'est pas divisible par 3.

n = int(input ("Entrez un nombre positif et divisible par 3 : "))

while n <=0 or n %3 != 0:
    n = int(input("Erreur. Entrez un nombre positif et divisible par 3 : "))

else:
    print("Merci !")