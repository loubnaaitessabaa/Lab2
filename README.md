Lab2 : Encapsulation et composition en Python

Travaux pratiques de programmation orientée objet en Python. Ce dépôt contient deux exercices autour d'un même thème, la gestion de comptes bancaires :

Encapsulation : protéger les données d'une classe (CompteBancaire).
Composition : faire collaborer deux classes sans héritage (Client et CompteBancaire).
Prérequis
Python 3.8 ou supérieur
Aucune dépendance externe
Installation et exécution
bash
git clone https://github.com/loubnaaitessabaa/Lab2.git
cd Lab2
python nom_du_fichier.py
Exercice 1 : Encapsulation
Objectif

Appliquer les principes d'encapsulation : attributs protégés et privés, propriétés, validation des données, séparation entre l'interface publique et l'implémentation interne.

Diagramme UML
+---------------------+
|   CompteBancaire    |
+---------------------+
| - _titulaire        |
| - __solde           |
+---------------------+
| + deposer()         |
| + retirer()         |
| + solde (propriété) |
+---------------------+
Travail demandé
Créer la classe CompteBancaire avec deux attributs : _titulaire (protégé) et __solde (privé).
Ajouter les méthodes deposer(montant) et retirer(montant) avec vérification de validité.
Exposer solde en lecture seule grâce à @property.
Empêcher toute modification directe du solde depuis l'extérieur.
Exemple d'utilisation
python
compte = CompteBancaire("Ali", 1000)
compte.deposer(200)
compte.retirer(150)
print(compte)          # Titulaire : Ali, Solde : 1050 €
print(compte.solde)    # 1050

compte.solde = 500     # AttributeError : la propriété est en lecture seule
Extensions
Historique des opérations dans une liste _operations.
Classe dérivée CompteEpargne avec un taux d'intérêt annuel et une méthode calculer_interet().
Remarque

En Python, un attribut préfixé par __ n'est pas réellement inaccessible : son nom est transformé en _CompteBancaire__solde (name mangling). L'encapsulation repose donc sur des conventions et non sur une interdiction stricte.

Exercice 2 : Composition
Objectif

Mettre en oeuvre l'association entre classes par composition : une classe en utilise une autre sans héritage (relation « a un »).

Diagramme UML
+------------------+           +------------------------+
|     Client       |<>-------->|     CompteBancaire     |
+------------------+           +------------------------+
| - nom: str       |           | - __solde: float       |
| - compte         |           +------------------------+
| + afficher()     |           | + deposer()            |
+------------------+           | + retirer()            |
                               | + get_solde()          |
                               +------------------------+
Travail demandé
Créer CompteBancaire avec les méthodes deposer, retirer, get_solde et un solde encapsulé.
Créer Client avec un nom et une instance de CompteBancaire.
Implémenter afficher() dans Client pour afficher son nom et le solde de son compte.
Exemple d'utilisation
python
cli = Client("Yassir")
cli.compte.deposer(300)
cli.compte.retirer(50)
cli.afficher()

Résultat attendu :

Client : Yassir, Solde : 250.0€
Extensions
Identifiant unique pour chaque compte.
Plusieurs comptes liés à un même client (liste).
Relevé d'opérations avec horodatage.
Structure du dépôt
Lab2/
├── README.md
├── compte_bancaire.py     # Exercice 1
└── client.py              # Exercice 2

Adapter les noms de fichiers à ceux présents dans le dépôt.

Concepts abordés
Attributs protégés (_x) et privés (__x)
Propriétés en lecture seule (@property)
Validation des données dans les méthodes
Composition entre classes
Héritage (extension CompteEpargne)
Auteure

loubnaaitessabaa : https://github.com/loubnaaitessabaa

Licence

Projet distribué sous licence MIT.
