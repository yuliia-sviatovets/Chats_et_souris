from fltk import *
from model import Carte, Contenu, Couleur, Jeton, Plateau
import random
import json

# ------------------------------------------------------------
# CONSTANTES ET VARIABLES
# ------------------------------------------------------------
image_carte = {Contenu.CHAT: "chat.png", Contenu.SOURIS: "souris.png"}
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
listes_des_jetons = list(touches_jetons.values())
long = 1000
jeton_choisi = Jeton.GREEN
couleur_choisie = Couleur.RED
animal_choisi = Contenu.VIDE
joueurs = ["batisseur ", "chercheur"]
scores = [0, 0]
vies_initiales = 5
vies = vies_initiales
phase_du_jeu = "menu"
trouvee = 0
mode_jeton = False
couleurs_choisies = []
nb_couleurs = 0
plateau = None


def redessine_preparation():
    efface_tout()
    dessine_grille()
    dessine_palette()
    bouton_retourne_cartes()
    bouton_complete()


def redessine_jeu():
    efface_tout()
    dessine_grille()
    dessine_palette_chercheur()
    dessine_jetons()


# ------------------------------------------------------------
# les vies
# ------------------------------------------------------------
def dessine_vies():
    texte(150, 100, "vies:" + str(vies), ancrage="center", taille=15, couleur="black")


# ------------------------------------------------------------
# SCORES
# ------------------------------------------------------------
def calcule_scores(gagne):
    if gagne:
        scores[1] = scores[1] + vies
    else:
        scores[0] = scores[0] + vies_initiales


def dessine_scores():
    for i in range(len(joueurs)):
        texte(
            850,
            100 + i * 30,
            joueurs[i] + " : " + str(scores[i]),
            ancrage="center",
            taille=15,
            couleur="black",
        )


# ------------------------------------------------------------
# AFFICHAGE
# ------------------------------------------------------------
def dessine_palette():
    x = 600
    y = 200
    options = [Contenu.VIDE, Contenu.CHAT, Contenu.SOURIS]
    taille = 60
    couleurs_a_afficher = couleurs_choisies
    for i in range(len(couleurs_a_afficher)):
        couleur = couleurs_a_afficher[i]
        y = 200 + i * 60

        for j in range(len(options)):
            cont = options[j]
            x = 800 + j * 60
            ep = 2 if (couleur == couleur_choisie and cont == animal_choisi) else 1
            rectangle(
                x,
                y,
                x + taille,
                y + taille,
                couleur="black",
                remplissage=couleur,
                epaisseur=ep,
            )
            if options[j] in image_carte:
                image(
                    x + taille // 2,
                    y + taille // 2,
                    image_carte[options[j]],
                    ancrage="center",
                )


def dessine_grille():
    t = taille_c()
    x_grille = 50
    y_grille = 200
    for ligne in range(nb_couleurs):
        for colonne in range(nb_couleurs):
            x = x_grille + colonne * t
            y = y_grille + ligne * t
            carte = plateau.obtenir_carte(ligne, colonne)
            fond = "white"
            if carte is not None:
                fond = carte.couleur
            rectangle(x, y, x + t, y + t, couleur="black", remplissage=fond)
            if carte is not None:
                if carte.contenu != Contenu.VIDE:
                    if phase_du_jeu == "preparation...." or carte.retournee:
                        if carte.contenu in image_carte:
                            image(
                                x + t // 2,
                                y + t // 2,
                                image_carte[carte.contenu],
                                ancrage="center",
                            )
                decalage = 0
                for jeton in carte.jetons:
                    cercle(
                        x + 15 + decalage, y + 65, 8, couleur="black", remplissage=jeton
                    )
                    decalage += 25
    dessine_scores()
    dessine_vies()
    dessine_boutons_sauvegarde()


# POUR LA TAILLE DE LA CASE
def taille_c():
    if nb_couleurs > 6:
        return 80
    return 120


# ------------------------------------------------------------
# sauvegarde
# ------------------------------------------------------------
def sauvegarder_partie(nom_fichier="sauvegarde.json"):
    grille_data = []
    if plateau is not None:
        for ligne in range(plateau.nb_lignes):
            ligne_data = []
            for colonne in range(plateau.nb_colonnes):
                carte = plateau.obtenir_carte(ligne, colonne)
                if carte is None:
                    ligne_data.append(None)
                else:
                    ligne_data.append(
                        {
                            "couleur": str(carte.couleur),
                            "contenu": str(carte.contenu),
                            "retournee": carte.retournee,
                            "jetons": [str(j) for j in carte.jetons],
                        }
                    )
            grille_data.append(ligne_data)

    donnees = {
        "phase_du_jeu": phase_du_jeu,
        "vies": vies,
        "vies_initiales": vies_initiales,
        "scores": scores,
        "nb_couleurs": nb_couleurs,
        "couleurs_choisies": [str(c) for c in couleurs_choisies],
        "trouvee": trouvee,
        "couleur_choisie": str(couleur_choisie),
        "animal_choisi": str(animal_choisi),
        "jeton_choisi": str(jeton_choisi),
        "mode_jeton": mode_jeton,
        "grille": grille_data,
    }

    with open(nom_fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f, indent=2)


# ------------------------------------------------------------
# charger
# ------------------------------------------------------------
def charger_partie():
    global \
        phase_du_jeu, \
        vies, \
        vies_initiales, \
        scores, \
        nb_couleurs, \
        couleurs_choisies, \
        trouvee, \
        couleur_choisie, \
        animal_choisi, \
        jeton_choisi, \
        mode_jeton, \
        plateau

    with open("sauvegarde.json", "r", encoding="utf-8") as f:
        donnees = json.load(f)

    phase_du_jeu = donnees["phase_du_jeu"]
    vies = donnees["vies"]
    vies_initiales = donnees["vies_initiales"]
    scores = donnees["scores"]
    nb_couleurs = donnees["nb_couleurs"]
    couleurs_choisies = [Couleur(c) for c in donnees["couleurs_choisies"]]
    trouvee = donnees["trouvee"]
    couleur_choisie = Couleur(donnees["couleur_choisie"])
    animal_choisi = Contenu(donnees["animal_choisi"])
    jeton_choisi = Jeton(donnees["jeton_choisi"])
    mode_jeton = donnees["mode_jeton"]

    plateau = Plateau(nb_couleurs, nb_couleurs)
    for ligne in range(nb_couleurs):
        for colonne in range(nb_couleurs):
            case_info = donnees["grille"][ligne][colonne]
            if case_info is not None:
                jetons_set = set()
                for j in case_info["jetons"]:
                    jetons_set.add(Jeton(j))
                carte = Carte(
                    Couleur(case_info["couleur"]),
                    Contenu(case_info["contenu"]),
                    retournee=case_info["retournee"],
                    jetons=jetons_set,
                )
                plateau.grille[ligne][colonne] = carte

    efface_tout()
    if phase_du_jeu == "menu":
        dessine_menu()
    elif phase_du_jeu == "choix_des_couleurs":
        menu_choix_couleurs()
    elif phase_du_jeu == "preparation....":
        dessine_grille()
        dessine_palette()
        bouton_retourne_cartes()
        bouton_complete()
    elif phase_du_jeu == "en cours de jeu....":
        dessine_grille()
        dessine_palette_chercheur()
        dessine_jetons()
    elif phase_du_jeu == "fin":
        dessine_fin(vies > 0)
    dessine_boutons_sauvegarde()


# ------------------------------------------------------------
# palettes pour les chercheurs
# ------------------------------------------------------------
def dessine_palette_chercheur():
    taille = 70
    X = 800
    Y = 200
    for i, animal in enumerate(listes_des_animeaux):
        Y = 200 + i * taille
        X = 800
        ep = 4 if animal == animal_choisi else 1
        rectangle(
            X,
            Y,
            X + taille,
            Y + taille,
            couleur="black",
            remplissage="white",
            epaisseur=ep,
        )
        if animal in image_carte:
            image(
                X + taille // 2,
                Y + taille // 2,
                image_carte[listes_des_animeaux[i]],
                ancrage="center",
            )


# ------------------------------------------------------------
#  dessiner les jetons pour les chercheurs
# ------------------------------------------------------------
def dessine_jetons():
    taille = 40
    x = 800
    y = 430
    for i, jeton in enumerate(listes_des_jetons):
        x = 800 + i * taille
        ep = 4 if jeton == jeton_choisi else 1
        cercle(x, y, 8, couleur="black", remplissage=jeton, epaisseur=ep)


# ------------------------------------------------------------
#  dessine le menu
# ------------------------------------------------------------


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
    dessine_boutons_sauvegarde()


# ------------------------------------------------------------
# dessine le menu intermediaire pour choisir les couleurs
# ------------------------------------------------------------
def menu_choix_couleurs():
    efface_tout()
    texte(
        500,
        100,
        "choisissez les couleurs des cartes ou random pour que le jeu choisisse automatiquement les couleurs",
        ancrage="center",
        taille=13,
        couleur="black",
    )
    for i, coul in enumerate(listes_des_couleurs):
        x = 115 + i * 70
        y = 220
        ep = 4 if coul in couleurs_choisies else 1
        rectangle(x, y, x + 60, y + 60, couleur="black", remplissage=coul, epaisseur=ep)

    # LE BOUTON POUR CHOISIR LES COULEURS

    rectangle(300, 500, 500, 550, couleur="black", remplissage="lightgreen")
    texte(390, 525, "CHOISIR", ancrage="center", taille=15, couleur="black")
    # LE BOUTON POUR LAISSER L'ORDINATEUR CHOISIR

    rectangle(520, 500, 720, 550, couleur="black", remplissage="lightblue")
    texte(600, 525, "RANDOM", ancrage="center", taille=15, couleur="black")
    dessine_boutons_sauvegarde()


def dessine_fin(gagne):
    efface_tout()
    if gagne:
        texte(
            500,
            150,
            "BRAVO, vous avez gagné !",
            ancrage="center",
            taille=20,
            couleur="green",
        )
    else:
        texte(500, 150, "vous avez perdu!", ancrage="center", taille=20, couleur="red")

    texte(
        500,
        300,
        "score des batisseurs :" + str(scores[0]),
        ancrage="center",
        taille=20,
        couleur="black",
    )
    texte(
        500,
        350,
        "score des chercheurs :" + str(scores[1]),
        ancrage="center",
        taille=20,
        couleur="black",
    )
    # la c'est pour que le joueur puisse quitter le jeu

    rectangle(400, 600, 600, 650, couleur="black", remplissage="red")
    texte(500, 625, "QUITTER", ancrage="center", taille=15, couleur="black")
    # la cest pour que le joueur puisse recommencer le jeu

    rectangle(400, 500, 600, 550, couleur="black", remplissage="lightblue")
    texte(500, 525, "RECOMMENCER", ancrage="center", taille=15, couleur="black")
    dessine_boutons_sauvegarde()


# ------------------------------------------------------------
# recommencer le jeu
# ------------------------------------------------------------


def recommencer_jeu():
    global plateau, vies, phase_du_jeu, trouvee, nb_couleurs, couleurs_choisies
    plateau = Plateau(nb_couleurs, nb_couleurs)
    vies = vies_initiales
    phase_du_jeu = "preparation...."
    trouvee = 0
    redessine_preparation()


# ------------------------------------------------------------
# quitter le jeu a la fin
# ------------------------------------------------------------


def quitter_jeu():
    ferme_fenetre()


# ------------------------------------------------------------
# retourner les cartes du plateau
# ------------------------------------------------------------
def bouton_retourne_cartes():
    rectangle(50, 150, 250, 200, couleur="black", remplissage="orange")
    texte(150, 175, "retourner ", ancrage="center", taille=15, couleur="black")


# -------------------------------------------------------------
# bouton compléter la grille
# -------------------------------------------------------------


def bouton_complete():
    rectangle(260, 150, 460, 200, couleur="black", remplissage="orange")
    texte(370, 175, "completer", ancrage="center", couleur="black", taille=15)


# -------------------------------------------------------------
# bouton de sauvegardes
# -------------------------------------------------------------
def dessine_boutons_sauvegarde():
    rectangle(740, 20, 860, 55, couleur="black", remplissage="lightgray")
    texte(800, 37, "SAUVEGARDER", ancrage="center", taille=11, couleur="black")

    rectangle(870, 20, 970, 55, couleur="black", remplissage="lightgray")
    texte(920, 37, "CHARGER", ancrage="center", taille=11, couleur="black")


def gerer_clic_sauvegarde(x, y):
    if 740 <= x <= 860 and 20 <= y <= 55:
        sauvegarder_partie()
        texte(
            850,
            75,
            "Partie sauvegardée !",
            ancrage="center",
            taille=12,
            couleur="green",
        )
        return True
    if 870 <= x <= 970 and 20 <= y <= 55:
        try:
            charger_partie()
            texte(
                850,
                75,
                "Partie chargée !",
                ancrage="center",
                taille=12,
                couleur="green",
            )
        except FileNotFoundError:
            texte(
                850,
                75,
                "Aucune sauvegarde trouvée",
                ancrage="center",
                taille=12,
                couleur="red",
            )
        return True
    return False


# -------------------------------------------------------------
# retourner les cartes
# ------------------------------------------------------------
def valider_preparation():
    global phase_du_jeu, animal_choisi, trouvee, nb_couleurs
    if plateau.est_pret(nb_couleurs):
        phase_du_jeu = "en cours de jeu...."
        animal_choisi = Contenu.VIDE
        for a in (Contenu.CHAT, Contenu.SOURIS):
            fait = False  # je lutilise pour retourner un seul chat et une seule souris
            for l in range(nb_couleurs):
                for c in range(nb_couleurs):
                    carte = plateau.obtenir_carte(l, c)
                    if not fait and carte is not None and carte.contenu == a:
                        carte.retourner()
                        trouvee += 1
                        fait = True
        redessine_jeu()

    else:
        texte(
            500,
            140,
            "Complète d'abord toutes les cases de la grille !",
            ancrage="center",
            taille=16,
            couleur="red",
        )


# ------------------------------------------------------------------------------------
# une fonction pour aider les batisseurs a crée le plateau parce que je suis gentille
# ------------------------------------------------------------------------------------
def cause_erreur(ligne, colonne, animal):
    if animal not in (Contenu.CHAT, Contenu.SOURIS):
        return
    if animal == Contenu.CHAT:
        nom = "un chat"
    else:
        nom = "une souris"

    sur_ligne = False
    for c in range(nb_couleurs):
        case = plateau.obtenir_carte(ligne, c)
        if case is not None and case.contenu == animal:
            sur_ligne = True

    sur_col = False
    for l in range(nb_couleurs):
        case = plateau.obtenir_carte(l, colonne)
        if case is not None and case.contenu == animal:
            sur_col = True

    if sur_ligne and sur_col:
        return "Il y a deja " + nom + " sur cette ligne et sur cette colonne !"
    if sur_ligne:
        return "Il y a deja " + nom + " sur cette ligne !"
    if sur_col:
        return "Il y a deja " + nom + " sur cette colonne !"
    return


def complete():
    if not couleurs_choisies:
        return
    for ligne in range(nb_couleurs):
        for colonne in range(nb_couleurs):
            if plateau.obtenir_carte(ligne, colonne) is None:
                couleur = random.choice(couleurs_choisies)
                carte = Carte(couleur, Contenu.VIDE)
                plateau.placer_carte(carte, ligne, colonne)


def gerer_clic_gauche(ev):
    global \
        couleur_choisie, \
        animal_choisi, \
        jeton_choisi, \
        phase_du_jeu, \
        nb_couleurs, \
        plateau, \
        couleurs_choisies, \
        mode_jeton, \
        trouvee, \
        vies

    x = abscisse(ev)
    y = ordonnee(ev)
    if gerer_clic_sauvegarde(x, y):
        pass

    if phase_du_jeu == "menu" and 400 <= x <= 600 and 600 <= y <= 650:
        phase_du_jeu = "choix_des_couleurs"
        efface_tout()
        menu_choix_couleurs()

    elif phase_du_jeu == "choix_des_couleurs":
        for i, coul in enumerate(listes_des_couleurs):
            x1 = 115 + i * 70
            y1 = 220
            if x1 <= x <= x1 + 60 and y1 <= y <= y1 + 60:
                if coul in couleurs_choisies:
                    couleurs_choisies.remove(coul)
                elif len(couleurs_choisies) < 8:
                    couleurs_choisies.append(coul)
                menu_choix_couleurs()

        if 300 <= x <= 500 and 500 <= y <= 550:
            if 3 <= len(couleurs_choisies) <= 8:
                nb_couleurs = len(couleurs_choisies)
                plateau = Plateau(nb_couleurs, nb_couleurs)
                couleur_choisie = couleurs_choisies[0]
                phase_du_jeu = "preparation...."
                redessine_preparation()
            else:
                texte(
                    500,
                    400,
                    "choisi un nombre de couleurs compris entres 3 et 8",
                    ancrage="center",
                    taille=14,
                    couleur="red",
                )

        if 520 <= x <= 720 and 500 <= y <= 550:
            nb_couleurs = random.randint(3, 8)
            plateau = Plateau(nb_couleurs, nb_couleurs)
            phase_du_jeu = "preparation...."
            couleurs_choisies = random.sample(listes_des_couleurs, nb_couleurs)
            couleur_choisie = couleurs_choisies[0]
            redessine_preparation()

    elif phase_du_jeu == "preparation....":
        # 1) Clic sur le bouton retourner en haut de la grille
        if 50 <= x <= 250 and 150 <= y <= 200:
            valider_preparation()
        elif 260 <= x <= 460 and 150 <= y <= 200:
            complete()
            redessine_preparation()

        else:
            # 2) Clic sur la grille
            colonne = (x - 50) // taille_c()
            ligne = (y - 200) // taille_c()
            if 0 <= ligne < nb_couleurs and 0 <= colonne < nb_couleurs:
                nouvelle_carte = Carte(couleur_choisie, animal_choisi)
                if plateau.verifier_placement(nouvelle_carte, ligne, colonne):
                    plateau.placer_carte(nouvelle_carte, ligne, colonne)
                    redessine_preparation()
                else:
                    redessine_preparation()
                    msg = cause_erreur(ligne, colonne, animal_choisi)
                    if msg is not None:
                        texte(500, 100, msg, ancrage="center", taille=14, couleur="red")
            # 3) Clic sur la palette (800 à 980 en x, 200 à 800 en y, cases de 60)
            else:
                options = [Contenu.VIDE, Contenu.CHAT, Contenu.SOURIS]
                taille = 60
                couleurs_a_afficher = couleurs_choisies
                if (
                    800 <= x < 800 + len(options) * taille
                    and 200 <= y < 200 + len(couleurs_a_afficher) * taille
                ):
                    j = (x - 800) // taille
                    i = (y - 200) // taille
                    couleur_choisie = couleurs_a_afficher[i]
                    animal_choisi = options[j]
                    redessine_preparation()

    elif phase_du_jeu == "en cours de jeu....":
        taille = 70
        X = 800
        for i, animal in enumerate(listes_des_animeaux):
            Y = 200 + i * taille
            if X <= x <= X + taille and Y <= y <= Y + taille:
                animal_choisi = animal
                mode_jeton = False
                redessine_jeu()
                break
        else:
            for i, jeton in enumerate(listes_des_jetons):
                x_jeton = 800 + i * 40
                y_jeton = 430
                if (
                    x_jeton - 11 <= x <= x_jeton + 11
                    and y_jeton - 11 <= y <= y_jeton + 11
                ):
                    jeton_choisi = jeton
                    mode_jeton = True
                    redessine_jeu()
            else:
                colonne = (x - 50) // taille_c()
                ligne = (y - 200) // taille_c()

                if 0 <= ligne < nb_couleurs and 0 <= colonne < nb_couleurs:
                    carte_choisie = plateau.obtenir_carte(ligne, colonne)
                    if carte_choisie is not None:
                        if mode_jeton:
                            if jeton_choisi in carte_choisie.jetons:
                                carte_choisie.retirer_jeton(jeton_choisi)
                            else:
                                carte_choisie.ajouter_jetons(jeton_choisi)
                            redessine_jeu()
                        elif (
                            not carte_choisie.retournee
                            and animal_choisi != Contenu.VIDE
                        ):
                            carte_choisie.retourner()
                            juste = carte_choisie.contenu == animal_choisi
                            if juste and animal_choisi != Contenu.VIDE:
                                trouvee += 1
                            if not juste:
                                vies -= 1
                            if vies == 0:
                                phase_du_jeu = "fin"
                                calcule_scores(False)
                                dessine_fin(False)
                            elif trouvee == nb_couleurs * 2:
                                phase_du_jeu = "fin"
                                calcule_scores(True)
                                dessine_fin(True)
                            else:
                                redessine_jeu()
                                if juste:
                                    texte(
                                        350,
                                        160,
                                        "BIEN VU CHAMPION ",
                                        ancrage="center",
                                        taille=20,
                                        couleur="green",
                                    )
                                else:
                                    texte(
                                        350,
                                        160,
                                        "une prochaine fois peut-être !",
                                        ancrage="center",
                                        taille=20,
                                        couleur="red",
                                    )

    elif phase_du_jeu == "fin":
        if 400 <= x <= 600 and 600 <= y <= 650:
            quitter_jeu()
            return True

        elif 400 <= x <= 600 and 500 <= y <= 550:
            recommencer_jeu()

    return False


def gerer_clic_droit(ev):
    x = abscisse(ev)
    y = ordonnee(ev)
    colonne = (x - 50) // taille_c()
    ligne = (y - 200) // taille_c()
    if (
        phase_du_jeu == "en cours de jeu...."
        and 0 <= ligne < nb_couleurs
        and 0 <= colonne < nb_couleurs
    ):
        carte_choisie = plateau.obtenir_carte(ligne, colonne)
        if carte_choisie is not None:
            if jeton_choisi in carte_choisie.jetons:
                carte_choisie.retirer_jeton(jeton_choisi)
            else:
                carte_choisie.ajouter_jetons(jeton_choisi)
            redessine_jeu()

    if (
        phase_du_jeu == "preparation...."
        and 0 <= ligne < nb_couleurs
        and 0 <= colonne < nb_couleurs
    ):
        plateau.retire_carte(ligne, colonne)
        redessine_preparation()


# hgkjdfhgk
