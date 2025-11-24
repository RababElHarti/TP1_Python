from contact import Contact

class Carnet:
    def __init__(self):
        self._contacts = []

    # Ajouter un contact
    def ajouter(self, contact: Contact):
        self._contacts.append(contact)

    # Recherche par fragment dans le nom (insensible à la casse)
    def recherche(self, fragment: str):
        fragment = fragment.lower()
        return [c for c in self._contacts if fragment in c.nom.lower()]

    # Affichage de tous les contacts
    def afficher_tous(self):
        for c in self._contacts:
            print(c)

    # Propriété lecture seule : nombre de contacts
    @property
    def nombre_contacts(self):
        return len(self._contacts)
