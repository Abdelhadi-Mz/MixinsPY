from datetime import datetime
import copy

class ValidationMixin:
    def valider_titre(self):
        if not getattr(self, "titre", None) or not self.titre.strip():
            raise ValueError("Le titre doit être renseigné")

class HistoriqueMixin:
    def __init__(self):
        self.historique = []

    def enregistrer_historique(self):
        etat = copy.deepcopy(self.__dict__)
        etat.pop("historique", None)
        self.historique.append((datetime.now(), etat))

    def afficher_historique(self):
        for dt, etat in self.historique:
            print(f"{dt}: {etat}")

class JournalisationMixin:
    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")

class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self)
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        self.valider_titre()
        self.journaliser(f"Tâche créée: {self.titre}")
        self.enregistrer_historique()

    def mettre_a_jour(self, nouvelle_description):
        self.journaliser(f"Modification de la tâche: {self.titre}")
        self.enregistrer_historique()
        self.description = nouvelle_description
        self.valider_titre()
t1 = Tache("Préparer rapport", "Rédiger le rapport trimestriel")
t1.mettre_a_jour("Rédiger et relire le rapport trimestriel")
t1.mettre_a_jour("Envoyer le rapport trimestriel au manager")
print("\nHistorique de la tâche :")
t1.afficher_historique()
