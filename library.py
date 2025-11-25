import book
import json

class Library:


    def __init__(self, file_in=None):
        self._library_l = []
        if file_in:
            with open(file_in, "r", encoding="utf-8") as f:
                data = json.load(f)
            self._ajout(data)


    def __str__(self):
        result = ""
        for b in self._library_l:
            result += str(b) + "\n"
        return result

    def tri_page(self):
        self._library_l.sort()
        return self._format_books_ai(self._library_l)



    def voyelle(self):
        voyelles = "AEIOUÀÉÈ"
        filtered = [b for b in self._library_l if b.titre[0].upper() in voyelles]
        filtered.sort(key=lambda b: b.titre)
        return self._format_books_ai(filtered)

    def ordre_alpha(self):
        filtered = [b for b in self._library_l if b.annee_publication < 1950]
        filtered.sort(key=lambda b: b.titre)
        return self._format_books(filtered)

    def modif_annee_page(self):
        for b in self._library_l:
            if b.nombre_pages < 200:
                b.annee_publication = 2000

    def page_multiple_100(self):
        for b in self._library_l:
            if b.nombre_pages % 100 == 0 and b.is_available:
                b.emprunter()

    def total_pages_D(self):
        total = 0
        for b in self._library_l:
            if b.auteur.startswith("D"):
                total += b.nombre_pages
        return total


    def _ajout(self, data):
        for item in data:
            b = book.Book(
                titre=item["title"],
                auteur=item["author"],
                annee_publication=item["publication_year"],
                nombre_pages=item["page_count"]
            )
            b.is_available = item["is_available"]
            self._library_l.append(b)


    def _format_books_ai(self, books_list):
        result = ""
        for b in books_list:
            result += f"{b.titre} | {b.auteur} | {b.nombre_pages} pages | {b.annee_publication} | Disponible: {b.is_available}\n"
        return result

    @property
    def library_l(self):
        return self._library_l
