# Saisie utilisateur

print("Quel est ton prénom ?")
name = str(input())

print("Prix d'un billet : ")
prix_billet = float(input())

print("Nombre de trajets : ")
nb_trajets = int(input())

print("Coût du repas total : ")
repas_total = float(input())

# Calculs

prix_trajets = prix_billet * nb_trajets
budget_total = prix_trajets + repas_total
moyenne_prix_trajet = prix_billet / nb_trajets
type_budget_total = prix_billet + repas_total

# Affichage

print(f"{name} Ton budget total est de {budget_total} CHF (soit {moyenne_prix_trajet} CHF par trajet). "
      f"Type de budget_total : {type(type_budget_total)})")
