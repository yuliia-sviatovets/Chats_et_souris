from fltk import *

long = 1000
cree_fenetre(
    long, long
)  # les trucs entre parentheses sont les dimentions de la fenêtre
marge = (long - 5 * 80) // 2
for ligne in range(5):
    for colonne in range(5):
        x = marge + colonne * 80
        y = marge + ligne * 80
        rectangle(x, y, x + 80, y + 80, couleur="black", remplissage="white")

while True:  # attend que l'utilisateur ferme la fenêtre
    ev = attend_ev()
    if type_ev(ev) == "Quitte":
        break
    if type_ev(ev) == "ClicGauche":  # il lit les coordonnées du clic
        x, y = abscisse(ev), ordonnee(ev)
        colonne = (x - marge) // 80
        ligne = (y - marge) // 80
        if 0 <= ligne < 5 and 0 <= colonne < 5:
            print(ligne + 1, colonne + 1)

    mise_a_jour()
ferme_fenetre()
