

def sauvegarde_library_ai(library, filename="book_out.py"):

    data_to_save = []
    for b in library.library_l:
        data_to_save.append({
            "title": b.titre,
            "author": b.auteur,
            "publication_year": b.annee_publication,
            "page_count": b.nombre_pages,
            "is_available": b.is_available
        })

    with open(filename, "w", encoding="utf-8") as f:
        f.write("books = ")
        f.write(repr(data_to_save))
        f.write("\n")

    print(f"Bibliothèque sauvegardée dans '{filename}'")
