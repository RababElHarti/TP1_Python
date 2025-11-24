from datetime import datetime

class JournalTaches:
    def __enter__(self):
        self.fichier = open("journal.txt", "a", encoding="utf-8")
        return self

    def enregistrer(self, tache: str):
        timestamp = datetime.now().isoformat()
        self.fichier.write(f"{timestamp} — {tache}\n")

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.fichier.close()

    # Optionnel : lire l'historique en ordre inverse
    def lire(self):
        with open("journal.txt", "r", encoding="utf-8") as f:
            lignes = f.readlines()
        for ligne in reversed(lignes):
            print(ligne.strip())
