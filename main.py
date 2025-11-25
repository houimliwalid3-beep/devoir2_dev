import library
from book_out import sauvegarde_library_ai



maBiblio = library.Library("book_in.json")

print("Bibliothèque triée par nombre de pages :")
print(maBiblio.tri_page())

print("Livres dont le titre commence par une voyelle :")
print(maBiblio.voyelle())

print("Livres publiés avant 1950 :")
print(maBiblio.ordre_alpha())

maBiblio.modif_annee_page()
maBiblio.page_multiple_100()

total = maBiblio.total_pages_D()
print(f"Nombre total de pages pour les auteurs commençant par D : {total}")

print("Bibliothèque après modifications :")
print(maBiblio.tri_page())

sauvegarde_library_ai(maBiblio)
