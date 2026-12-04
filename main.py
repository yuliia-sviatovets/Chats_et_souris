from fltk import *
from model import Carte, Contenu, Couleur, Jeton, Plateau

# ------------------------------------------------------------
# CONSTANTES ET VARIABLES
# ------------------------------------------------------------

touches_couleurs = {
    "r": Couleur.RED,
    "v": Couleur.GREEN,
    "b": Couleur.BLUE,
    "j": Couleur.YELLOW,
    "m": Couleur.BROWN,
    "g": Couleur.GREY,
    "o": Couleur.ORANGE,
    "l": Couleur.PURPLE,
    "p": Couleur.PINK,
    "n": Couleur.BLACK,
}
touches_animeaux = {"c": Contenu.CHAT, "s": Contenu.SOURIS, "e": Contenu.VIDE}
touches_jetons = {"a": Jeton.GREEN, "z": Jeton.GRAY, "w": Jeton.WHITE}
listes_des_couleurs = list(touches_couleurs.values())
listes_des_animeaux = list(touches_animeaux.values())
long = 1000
marge = (long - 5 * 80) // 2
plateau = Plateau(5, 5)

jeton_choisi = Jeton.GREEN
couleur_choisie = Couleur.RED
animal_choisi = Contenu.VIDE
vies = 5
phase_du_jeu = "menu"
trouvee = 0


# ------------------------------------------------------------
# AFFICHAGE
# ------------------------------------------------------------
def dessine_palette():
    for i in range(len(listes_des_couleurs)):
        b = 200 + i * 60
        ep = 2
        if listes_des_couleurs[i] == couleur_choisie:
            ep = 6
        rectangle(
            b,
            750,
            b + 50,
            810,
            couleur="black",
            remplissage=listes_des_couleurs[i],
            epaisseur=ep,
        )
    for i in range(len(listes_des_animeaux)):
        k = 200 + i * 200
        ep = 2
        if listes_des_animeaux[i] == animal_choisi:
            ep = 6
        rectangle(
            k, 830, k + 50, 880, couleur="black", remplissage="white", epaisseur=ep
        )
        texte(
            k + 25,
            855,
            listes_des_animeaux[i],
            ancrage="center",
            taille=12,
            couleur="black",
        )


def dessine_grille():
    for ligne in range(5):
        for colonne in range(5):
            x = marge + colonne * 80
            y = marge + ligne * 80
            carte = plateau.obtenir_carte(ligne, colonne)
            fond = "white"
            if carte is not None:
                fond = carte.couleur
            rectangle(x, y, x + 80, y + 80, couleur="black", remplissage=fond)
            if carte is not None:
                if carte.contenu != "vide":
                    if phase_du_jeu == "preparation...." or carte.retournee:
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
        "pour les animaux :c=chat s=souris e=aucun animal",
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
    texte(
        500,
        400,
        "clic droit en préparation = retirer une carte",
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
    rectangle(400, 600, 600, 650, couleur="black", remplissage="lightgreen")
    texte(500, 625, "CONTINUER", ancrage="center", taille=15, couleur="black")


# ------------------------------------------------------------
# BOUCLE PRINCIPALE
# ------------------------------------------------------------


cree_fenetre(long, long)
dessine_menu()
while True:
    ev = attend_ev()
    if type_ev(ev) == "Quitte":
        break

    # ----- touches -----
    if type_ev(ev) == "Touche":
        t = touche(ev)
        if t in touches_couleurs:
            couleur_choisie = touches_couleurs[t]
        elif t in touches_animeaux:
            animal_choisi = touches_animeaux[t]
        elif t in touches_jetons:
            jeton_choisi = touches_jetons[t]
        elif t == "f" and phase_du_jeu == "preparation....":
            if plateau.est_pret(5):
                phase_du_jeu = "en cours de jeu...."
                animal_choisi = Contenu.VIDE
                for a in (Contenu.CHAT, Contenu.SOURIS):
                    fait = False
                    for l in range(5):
                        for c in range(5):
                            carte = plateau.obtenir_carte(l, c)
                            if not fait and carte is not None and carte.contenu == a:
                                carte.retourner()
                                trouvee += 1
                                fait = True
                efface_tout()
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

    # ----- clic gauche -----
    if type_ev(ev) == "ClicGauche":
        x = abscisse(ev)
        y = ordonnee(ev)
        print(x, y)
        if phase_du_jeu == "menu" and 400 <= x <= 600 and 600 <= y <= 650:
            phase_du_jeu = "preparation...."
            efface_tout()
            dessine_grille()
            dessine_palette()

        else:
            colonne = (x - marge) // 80
            ligne = (y - marge) // 80
            print(ligne, colonne)
            if 0 <= ligne < 5 and 0 <= colonne < 5:
                if phase_du_jeu == "preparation....":
                    nouvelle_carte = Carte(couleur_choisie, animal_choisi)
                    plateau.placer_carte(nouvelle_carte, ligne, colonne)
                    efface_tout()
                    dessine_grille()
                    dessine_palette()
                elif phase_du_jeu == "en cours de jeu....":
                    carte_choisie = plateau.obtenir_carte(ligne, colonne)
                    if carte_choisie is not None and not carte_choisie.retournee:
                        carte_choisie.retourner()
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
            elif phase_du_jeu == "preparation....":
                for i in range(len(listes_des_couleurs)):
                    b = 200 + 60 * i
                    if b <= x <= b + 50 and 750 <= y <= 810:
                        couleur_choisie = listes_des_couleurs[i]
                        efface_tout()
                        dessine_grille()
                        dessine_palette()
                for i in range(len(listes_des_animeaux)):
                    k = 200 + 200 * i
                    if k <= x <= k + 50 and 830 <= y <= 880:
                        animal_choisi = listes_des_animeaux[i]
                        efface_tout()
                        dessine_grille()
                        dessine_palette()

    # ----- clic droit (jetons) -----
    if type_ev(ev) == "ClicDroit":
        x = abscisse(ev)
        y = ordonnee(ev)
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
        if phase_du_jeu == "preparation...." and 0 <= ligne < 5 and 0 <= colonne < 5:
            plateau.retire_carte(ligne, colonne)
            efface_tout()
            dessine_grille()
            dessine_palette()
    mise_a_jour()
ferme_fenetre()
