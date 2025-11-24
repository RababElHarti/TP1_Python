class Convertisseur:
    # Attribut de classe
    taux_eur_dh = 10.9

    # Méthode statique : convertir euros → dirhams
    @staticmethod
    def vers_dh(euros: float) -> float:
        return euros * Convertisseur.taux_eur_dh

    # Méthode statique optionnelle : convertir dirhams → euros
    @staticmethod
    def vers_eur(dirhams: float) -> float:
        return dirhams / Convertisseur.taux_eur_dh

    # Méthode de classe : mettre à jour le taux
    @classmethod
    def mettre_a_jour_taux(cls, nv_taux: float):
        cls.taux_eur_dh = nv_taux
