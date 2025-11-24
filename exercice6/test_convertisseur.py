from convertisseur import Convertisseur

montant = 100

# Avant mise à jour
print("Avant mise à jour :", Convertisseur.vers_dh(montant))

# Mise à jour du taux
Convertisseur.mettre_a_jour_taux(11.2)

# Après mise à jour
print("Après mise à jour  :", Convertisseur.vers_dh(montant))

# Test optionnel : conversion inverse
dirhams = 1120
print("Conversion inverse :", Convertisseur.vers_eur(dirhams))
