from fltk import *

long = 1000
cree_fenetre(long , long)# les trucs entre parentheses sont les dimentions de la fenêtre
marge = (long-5*80)//2
palettes = ["red", "green", "blue", "yellow", "marron", "grey", "orange", "violet", "pink", "black"]
couleurs = [["white"]*5 for i in range(5)]#elles sont toutes blanches au debut
objet=[[None]*5 for i in range(5)]
couleur_choisie = "red"
animal_choisi = None
phase_du_jeu = "preparation...."
def deja_la(animal,couleur):
            for l in range(5):
                for c in range(5):
                    if objet[l][c] == animal and couleurs[l][c] == couleur:
                        return True
            return False
def dessine_grille():
    for ligne in range (5):
        for colonne in range (5):
            x= marge+ colonne*80
            y= marge+ ligne*80
            rectangle ( x,y, x+80,y+80, couleur = "black" , remplissage = couleurs[ligne][colonne])
            if objet[ligne][colonne] is not None and phase_du_jeu=="preparation....":
                texte(x+40,y+40, objet[ligne][colonne], ancrage = "center",taille=14, couleur ="black")
dessine_grille()
while True:# attend que l'utilisateur ferme la fenêtre
    ev = attend_ev()
    if type_ev(ev) == "Quitte":
        break
    if type_ev (ev) == "Touche":
        t= touche(ev)
        if t == "r":
            couleur_choisie = "red"
        elif t == "v":
            couleur_choisie = "green"
        elif t == "b":
            couleur_choisie = "blue"
        elif t == "j":
            couleur_choisie = "yellow"
        elif t == "m":
            couleur_choisie = "brown"
        elif t == "g":
            couleur_choisie = "grey"
        elif t== "o":
            couleur_choisie = "orange"
        elif t== "l":
            couleur_choisie = "purple"
        elif t== "p":
            couleur_choisie = "pink"
        elif t== "n":
            couleur_choisie = "black"
        elif t== "c":
            animal_choisi = "chat"
        elif t== "s":
            animal_choisi = "souris"
        elif t== "e":
            animal_choisi= None
        elif t=="f":
            phase_du_jeu = "en cours de jeu...."
    if type_ev (ev) == "ClicGauche":#il lit les coordonnées du clic
        x,y = abscisse(ev), ordonnee(ev)
        colonne = (x-marge)//80
        ligne = (y-marge)//80
        if 0<=ligne<5 and 0<=colonne<5:
            if (animal_choisi is None or not deja_la(animal_choisi,couleur_choisie))and phase_du_jeu=="preparation....":
                couleurs[ligne][colonne] = couleur_choisie
                objet[ligne][colonne] = animal_choisi

                dessine_grille()
        dessine_grille()
    mise_a_jour()
ferme_fenetre()
