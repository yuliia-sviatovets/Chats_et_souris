import modele
from fltk import *

# --------------------------------------------------------------------------------------------------------------------------------------------------------------------
# CONSTANTE ET VARIABLES
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------

touches_couleurs = {
    "r": "red",
    "v": "green",
    "b": "blue",
    "j": "yellow",
    "m": "brown",
    "g": "grey",
    "o": "orange",
    "l": "purple",
    "p": "pink",
    "n": "black",
}
touches_animaux = {"c": "chat", "s": "souris", "e": "vide"}
touches_jetons = {"a": "green", "z": "grey", "w": "white"}
long = 1000
cree_fenetre(
    long, long
)  # les trucs entre parentheses sont les dimentions de la fenêtre
marge = (long - 5 * 80) // 2
plateau = modele.Plateau(5, 5)
jeton_choisi = "green"
couleur_choisie = "red"
vies = 5
animal_choisi = "vide"
phase_du_jeu = "menu"
trouvee = 0
case_trouvees = []

# --------------------------------------------------------------------------------------------------------------------------------------------------------------------
# AFFICHAGE
# --------------------------------------------------------------------------------------------------------------------------------------------------------------------


def dessine_grille():
    for ligne in range(5):
        for colonne in range(5):
            x = marge + colonne * 80
            y = marge + ligne * 80
            carte = plateau.obtenir_carte(ligne, colonne)
            fond = "white"
            if carte is not None:  # le frond prend la couleur de la carte choisis
                fond = carte.couleur
            rectangle(
                x, y, x + 80, y + 80, couleur="black", remplissage=fond
            )  # replissage de couleur et des bordures
            if (
                carte is not None and carte.contenu != "vide"
            ):  # ecrit chat ou souris si cest en phase de prepa ou elle a ete retrouvée
                if (
                    phase_du_jeu == "preparation...."
                    or (ligne, colonne) in case_trouvees
                ):
                    texte(
                        x + 40,
                        y + 40,
                        carte.contenu,
                        ancrage="center",
                        taille=14,
                        couleur="black",
                    )
                decalage = 0
                for jeton in carte.jetons:
                    cercle(
                        x + 15 + decalage, y + 65, 8, couleur="black", remplissage=jeton
                    )
                    decalage += 25


def dessine_menu():
    efface_tout()
    texte(
        500,
        100,
        "BIENVENUE DANS LE JEU DES ANIMAUX",
        ancrage="center",
        taille=30,
        couleur="black",
    )
    texte(
        500,
        200,
        "vous pouvez choisir la couleur comme suit :r=rouge  v=vert  b=bleu  j=jaune",
        ancrage="center",
        couleur="black",
        taille=15,
    )
    texte(
        500,
        250,
        "m=marron  g=gris  o=orange  l=violet  p=rose  n=noir",
        ancrage="center",
        couleur="black",
        taille=15,
    )
    texte(
        500,
        300,
        "pour les animeaux :c=chat s=souris e=aucun animal",
        ancrage="center",
        couleur="black",
        taille=15,
    )
    texte(
        500,
        500,
        "appuyer sur continuer pour commencer le jeu BONNE CHANCE!",
        ancrage="center",
        couleur="black",
        taille=15,
    )
    texte(
        500,
        350,
        "jetons : a=vert  z=gris  w=blanc ATTENTION clic droit ",
        ancrage="center",
        couleur="black",
        taille=15,
    )
    rectangle(400, 600, 600, 650, couleur="black", remplissage="lightgreen")
    texte(500, 625, "CONTINUER", ancrage="center", taille=15, couleur="black")


dessine_menu()
while True:  # attend "que l'utilisateur ferme la fenêtre
    ev = attend_ev()
    if type_ev(ev) == "Quitte":
        break

    if (
        type_ev(ev) == "Touche"
    ):  # pour que le joueur puisse utiliser le clavier pour selectionner les couleurs mais aussi les animeaux
        t = touche(ev)
        if t in touches_couleurs:
            couleur_choisie = touches_couleurs[t]
        elif t in touches_animaux:
            animal_choisi = touches_animaux[t]
        elif t in touches_jetons:
            jeton_choisi = touches_jetons[t]
        elif t == "f" and phase_du_jeu == "preparation....":
            if plateau.est_pret(5):
                phase_du_jeu = "en cours de jeu...."
                animal_choisi = "vide"
                for a in ("chat", "souris"):
                    fait = False
                    for l in range(5):
                        for c in range(5):
                            carte = plateau.obtenir_carte(l, c)
                            if not fait and carte.contenu == a:
                                carte.retourner()
                                trouvee += 1
                                fait = True

                efface_tout()  # effacer tout pur redessiner la grille complétement
                dessine_grille()
            else:
                texte(
                    500,
                    200,
                    "doucement champion! ton plateau a autant de trou qu'un gruyére",
                    ancrage="center",
                    taille=20,
                    couleur="yellow",
                )
    if type_ev(ev) == "ClicGauche":  # il lit les coordonnées du clic
        x, y = abscisse(ev), ordonnee(ev)
        if phase_du_jeu == "menu" and 400 <= x <= 600 and 600 <= y <= 650:
            phase_du_jeu = "preparation...."
            efface_tout()  # meme chose
            dessine_grille()
        else:
            colonne = (x - marge) // 80  # combien de cases
            ligne = (y - marge) // 80
            if (
                0 <= ligne < 5 and 0 <= colonne < 5
            ):  # ignore les clics en dehors de la grille
                if phase_du_jeu == "preparation....":
                    nouvelle_carte = modele.Carte(
                        couleur_choisie, animal_choisi
                    )  # poser une nouvelle carte
                    plateau.placer_carte(
                        nouvelle_carte, ligne, colonne
                    )  # verifier quelle respect les regles
                    efface_tout()
                    dessine_grille()
                elif phase_du_jeu == "en cours de jeu....":
                    carte_choisie = plateau.obtenir_carte(ligne, colonne)
                    if carte_choisie is not None and not carte_choisie.retournee:
                        carte_choisie.retourner()  # la carte désignée est toujours retournée
                        juste = carte_choisie.contenu == animal_choisi
                        if juste and animal_choisi != "vide":
                            trouvee += 1
                        if not juste:
                            vies -= 1
                        efface_tout()
                        dessine_grille()
                        if vies == 0:
                            phase_du_jeu = "fin"
                            texte(
                                300,
                                200,
                                "vous avez perdu!",
                                ancrage="center",
                                taille=20,
                                couleur="red",
                            )
                        elif trouvee == 10:
                            phase_du_jeu = "fin"
                            texte(
                                300,
                                200,
                                "BRAVO, vous avez gagné !",
                                ancrage="center",
                                taille=20,
                                couleur="green",
                            )
                        elif juste:
                            texte(
                                300,
                                200,
                                "Bravo ! ou coup de chance!",
                                ancrage="center",
                                taille=20,
                                couleur="green",
                            )
                        else:
                            texte(
                                300,
                                200,
                                "une prochaine fois peut-être !",
                                ancrage="center",
                                taille=20,
                                couleur="red",
                            )
                        texte(
                            300,
                            250,
                            "il vous reste " + str(vies) + " vies",
                            ancrage="center",
                            taille=20,
                            couleur="black",
                        )
    if type_ev(ev) == "ClicDroit":
        x, y = abscisse(ev), ordonnee(ev)
        colonne = (x - marge) // 80
        ligne = (y - marge) // 80
        if (
            phase_du_jeu == "en cours de jeu...."
            and 0 <= ligne < 5
            and 0 <= colonne < 5
        ):
            carte_choisie = plateau.obtenir_carte(ligne, colonne)
            if carte_choisie is not None:
                if jeton_choisi in carte_choisie.jetons:
                    carte_choisie.retirer_jeton(jeton_choisi)
                else:
                    carte_choisie.ajouter_jetons(jeton_choisi)
                efface_tout()
                dessine_grille()
                texte(
                    300,
                    250,
                    "il vous reste " + str(vies) + " vies",
                    ancrage="center",
                    taille=20,
                    couleur="black",
                )
    mise_a_jour()
ferme_fenetre()
