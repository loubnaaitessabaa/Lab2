class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        if solde_initial < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self._titulaire = titulaire      # protégé (convention)
        self.__solde = solde_initial     # privé (name mangling)
        self._operations = []            # historique

    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            self._operations.append(("dépôt", montant))
        else:
            print("Montant invalide.")

    def retirer(self, montant):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            self._operations.append(("retrait", montant))
        else:
            print("Fonds insuffisants ou montant invalide.")

    @property
    def solde(self):
        return self.__solde

    @property
    def operations(self):
        return list(self._operations)  # copie: l'historique ma-yt3adelch mn berra

    def __str__(self):
        return f"Titulaire : {self._titulaire}, Solde : {self.solde} €"


class CompteEpargne(CompteBancaire):
    def __init__(self, titulaire, solde_initial=0, taux_annuel=0.03):
        super().__init__(titulaire, solde_initial)
        self._taux_annuel = taux_annuel

    def calculer_interet(self):
        """Intérêt annuel, sans modifier le solde."""
        return self.solde * self._taux_annuel

    def appliquer_interet(self):
        """Ajoute l'intérêt au solde via deposer()."""
        self.deposer(self.calculer_interet())