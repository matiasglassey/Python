x = 8
y = 8
if x > y :
    print(f"X est plus grand que Y")

else:
    print("Y est plus grand que X")

    if x :
        print("X est différent de zéro")

if x > y:
    print("X est plus grand")
elif x < y:
    print("Y est plus petit")
else :
    print("Ils sont égaux")

# Plusieurs if à la suite vont tous être effectués / tandis que if suivi de elif va s'arrêter dès qu'une des conditions est juste

if x > y:
    print("X est plus grand")
elif x >= y:
    print("XX est plus grand")



# Exercice 1 conditions


# S'il est inférieur à 7ans c'est un nouveau né
age = int(input("Entrez un âge : "))
if age < 7:
    print('Vous êtes un nouveau né')

# S'il est inférieur à 12 c'est un enfant
elif age < 12:
    print('Vous êtes un enfant')

# S'il est inférieur à 19 ans c'est un adolescent
elif age < 19:
    print('Vous êtes un adolescent')

# S'il est inférieur à 65 ans c'est un adulte
elif age < 65:
    print('Vous êtes un adulte')

# Sinon c'est une personne agée
else:
    print('Vous êtes une personne agée')