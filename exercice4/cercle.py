from math import pi

class Cercle:
    def __init__(self, rayon: float):
        self._rayon = None
        self.rayon = rayon  # Utilise la propriété pour validation

    # Propriété rayon avec contrôle
    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        if valeur <= 0:
            raise ValueError("Le rayon doit être positif et non nul.")
        self._rayon = valeur

    # Propriété perimetre calculée à la demande
    @property
    def perimetre(self):
        return 2 * pi * self._rayon

    # Propriété surface calculée à la demande
    @property
    def surface(self):
        return pi * self._rayon ** 2

    # Méthode optionnelle : agrandir le rayon en pourcentage
    def agrandir(self, pourcentage: float):
        if pourcentage < 0:
            raise ValueError("Le pourcentage doit être positif.")
        self._rayon *= (1 + pourcentage / 100)
