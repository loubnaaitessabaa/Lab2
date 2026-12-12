from datetime import datetime
from itertools import count


class CompteBancaire:
    _compteur_id = count(1)  # attribut de classe: kay3ti 1, 2, 3...

    def __init__(self, solde_initial=0.0):
        self.__id = next(CompteBancaire._compteur_id)
        self.__solde = solde_initial
        self.__operations = []

    @property
    def id(self):
        return self.__id

    def _enregistrer(self, type_op, montant):
        self.__operations.append((datetime.now(), type_op, montant, self.__solde))

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._enregistrer("dépôt", montant)

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._enregistrer("retrait", montant)

    def get_solde(self):
        return self.__solde

    def releve(self):
        lignes = [f"Relevé du compte n°{self.__id}"]
        for date, type_op, montant, solde in self.__operations:
            lignes.append(
                f"{date:%Y-%m-%d %H:%M:%S} | {type_op:<8} | "
                f"{montant:>8.2f} € | solde: {solde:.2f} €"
            )
        return "\n".join(lignes)


class Client:
    def __init__(self, nom):
        self.nom = nom
        self.comptes = [CompteBancaire()]  # composition: l-client howa li kaykhlq l-comptes

    @property
    def compte(self):
        """Compte principal (bach l-code l-9dim `cli.compte` ybqa ykhdem)."""
        return self.comptes[0]

    def ouvrir_compte(self, solde_initial=0.0):
        nouveau = CompteBancaire(solde_initial)
        self.comptes.append(nouveau)
        return nouveau

    def afficher(self):
        for c in self.comptes:
            print(f"Client : {self.nom}, Compte n°{c.id}, Solde : {c.get_solde()}€")