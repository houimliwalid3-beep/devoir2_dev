class Book:
    """
    Classe représentant un livre.
    """
    def __init__(self, titre, auteur, annee_publication, nombre_pages):
        self._titre = titre
        self._auteur = auteur
        self._annee_publication = annee_publication
        self._nombre_pages = nombre_pages
        self._is_available = False


    def __str__(self):
        return (f"Titre: {self._titre}, Auteur: {self._auteur}, "
                f"Année: {self._annee_publication}, Pages: {self._nombre_pages}, "
                f"Emprunté: {'Oui' if not self._is_available else 'Non'}")

    def __lt__(self, other):
        return self._nombre_pages > other._nombre_pages

    #
    def emprunter(self):
        if self._is_available:
            self._is_available = False
            return f"Le livre '{self._titre}' a été emprunté."
        else:
            return f"Le livre '{self._titre}' est déjà emprunté."

    def retourner(self):
        if not self._is_available:
            self._is_available = True
            return f"Le livre '{self._titre}' a été retourné."
        else:
            return f"Le livre '{self._titre}' n'était pas emprunté."

    # Getters
    @property
    def titre(self):
        return self._titre

    @property
    def auteur(self):
        return self._auteur

    @property
    def annee_publication(self):
        return self._annee_publication

    @annee_publication.setter
    def annee_publication(self, value):
        self._annee_publication = value

    @property
    def nombre_pages(self):
        return self._nombre_pages

    @property
    def is_available(self):
        return self._is_available

    @is_available.setter
    def is_available(self, value):
        self._is_available = value


if __name__ == "__main__":
    # Petit test unitaire
    livre = Book("Test", "Auteur", 2020, 150)
    print(livre)
    print(livre.emprunter())
    print(livre.retourner())
