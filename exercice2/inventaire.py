from article import Article

# Création des objets Article
a1 = Article("A01", "Clavier mécanique", 45.0, 10)
a2 = Article("A02", "Souris gaming", 25.0, 15)
a3 = Article("A03", "Écran 24 pouces", 120.0, 5)

articles = (a1, a2, a3)

# Affichage des articles
for a in articles:
    print(a)

# Calcul de la valeur totale de l'inventaire
total = sum(a.valeur_stock() for a in articles)
print(f"Valeur d’inventaire : {total:.2f} €")

# Test optionnel : approvisionnement
a1.approvisionner(5)
