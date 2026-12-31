from fltk import *
from model import Carte, Contenu, Couleur, Jeton, Plateau
import random
import json

image_carte = {Contenu.CHAT: "chat.png", Contenu.SOURIS: "souris.png"}
touches_couleurs = {
    "r": Couleur.RED, "v": Couleur.GREEN, "b": Couleur.BLUE, "j": Couleur.YELLOW,
    "m": Couleur.BROWN, "g": Couleur.GREY, "o": Couleur.ORANGE, "l": Couleur.PURPLE,
    "p": Couleur.PINK, "n": Couleur.BLACK,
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
nb_slots= 10
slot_actuel= 1

# Rafraîchit l'écran pendant la phase de construction du plateau.
def redessine_preparation():
    """Efface l'écran puis redessine la grille, 
    la palette du bâtisseur et 
    les boutons de préparation."""
    efface_tout()
    dessine_grille()
    dessine_palette()
    bouton_retourne_cartes()
    bouton_complete()

# Rafraîchit l'écran pendant la phase de recherche.
def redessine_jeu():
    """Efface l'écran puis redessine la grille,
     la palette du chercheur et les jetons."""
    efface_tout()
    dessine_grille()
    dessine_palette_chercheur()
    dessine_jetons()

def dessine_vies():
    """Affiche le nombre de vies restantes à l'écran."""

    texte(150, 100, "vies:" + str(vies), ancrage="center", taille=15, couleur="black")

def calcule_scores(gagne):
    """Ajoute les points de la manche au chercheur en cas de victoire
     ou au bâtisseur sinon."""

    if gagne:
        scores[1] = scores[1] + vies
    else:
        scores[0] = scores[0] + vies_initiales

def dessine_scores():
    """Affiche les scores actuels du bâtisseur et du chercheur."""
    for i in range(len(joueurs)):
        texte(850, 100 + i * 30, joueurs[i] + " : " + str(scores[i]), ancrage="center", taille=15, couleur="black")

def dessine_palette():
    """Affiche les cases de couleurs et d'animaux disponibles pour le bâtisseur."""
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
            rectangle(x, y, x + taille, y + taille, couleur="black", remplissage=couleur, epaisseur=ep)
            if options[j] in image_carte:
                image(x + taille // 2, y + taille // 2, image_carte[options[j]], ancrage="center")

def dessine_grille():
    """Dessine la grille du plateau, 
        les animaux visibles et
        les jetons posés sur les cartes."""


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
                    # Les animaux restent visibles pour le bâtisseur, mais cachés tant que la carte n'est pas retournée.
                    if phase_du_jeu == "preparation...." or carte.retournee:
                        if carte.contenu in image_carte:
                            image(x + t // 2, y + t // 2, image_carte[carte.contenu], ancrage="center")
                decalage = 0
                for jeton in carte.jetons:
                    cercle(x + 15 + decalage, y + 65, 8, couleur="black", remplissage=jeton)
                    decalage += 25
    dessine_scores()
    dessine_vies()
    dessine_boutons_sauvegarde()
#-----------------------------------------
# gere les clics la taille des cases
#-----------------------------------------
def taille_c():
    """Renvoie 80 pixels si nb_couleurs dépasse 6, et 120 pixels sinon."""

    if nb_couleurs > 6:
        return 80
    return 120
#------------------------------------------
# sauvgarder avec des slot
#------------------------------------------
def sauvegarder_partie(nom_fichier=None):
    """Enregistre l'état de la partie et la grille
         dans le fichier JSON du slot choisi."""

    if nom_fichier ==None:
        nom_fichier= f"slot_{slot_actuel}.json"
    grille_data = []
    if plateau is not None:
        for ligne in range(plateau.nb_lignes):
            ligne_data = []
            for colonne in range(plateau.nb_colonnes):
                carte = plateau.obtenir_carte(ligne, colonne)
                if carte is None:
                    ligne_data.append(None)
                else:
                    ligne_data.append({
                        "couleur": str(carte.couleur),
                        "contenu": str(carte.contenu),
                        "retournee": carte.retournee,
                        "jetons": [str(j) for j in carte.jetons],
                    })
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

# Recharge l'état complet de la partie puis redessine l'écran de la phase actuelle.
def charger_partie(nom_fichier= None):
    """Charge l'état de la partie et la grille 
        depuis un fichier JSON puis redessine l'écran."""
    global phase_du_jeu, vies, vies_initiales, scores, nb_couleurs, couleurs_choisies, trouvee, couleur_choisie, animal_choisi, jeton_choisi, mode_jeton, plateau
    if nom_fichier== None:
        nom_fichier = f"slot_{slot_actuel}.json"
    with open(nom_fichier, "r", encoding="utf-8") as f:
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


def dessine_slots():
    """Dessine les 10 boutons de slots en mettant en évidence
     le slot actif """
    for i in range(1, nb_slots + 1):
        idx = i - 1
        ligne = idx // 5 #pour avoir soit la premiere ligne ou la deuxiemme 
        col = idx % 5 # pour avoir 4colonne de 0 a 4
        x1 = 280 + col * 82
        x2 = x1 + 74
        y1 = 15 + ligne * 28
        y2 = y1 + 22
        fond = "lightblue" if i == slot_actuel else "white"
        ep = 3 if i == slot_actuel else 1
        rectangle(x1, y1, x2, y2, couleur="black", remplissage=fond, epaisseur=ep)
        texte(x1 + 37, y1 + 11, f"S{i}", ancrage="center", taille=9, couleur="black")

def gerer_clic_slots(x, y):
    """Sélectionne le slot cliqué,
     met à jour son affichage et 
     renvoie True si un slot est touché."""
    global slot_actuel
    for i in range(1, nb_slots + 1):
        idx = i - 1
        ligne = idx // 5
        col = idx % 5
        x1 = 280 + col * 82
        x2 = x1 + 74
        y1 = 15 + ligne * 28
        y2 = y1 + 22
        if x1 <= x <= x2 and y1 <= y <= y2:
            slot_actuel = i
            dessine_slots()
            return True
    return False




def dessine_palette_chercheur():
    """Affiche les animaux que le chercheur peut sélectionner."""
    taille = 70
    X = 800
    Y = 200
    for i, animal in enumerate(listes_des_animeaux):
        Y = 200 + i * taille
        X = 800
        ep = 4 if animal == animal_choisi else 1
        rectangle(X, Y, X + taille, Y + taille, couleur="black", remplissage="white", epaisseur=ep)
        if animal in image_carte:
            image(X + taille // 2, Y + taille // 2, image_carte[listes_des_animeaux[i]], ancrage="center")

def dessine_jetons():
    """Affiche les jetons que le chercheur peut sélectionner."""
    taille = 40
    x = 800
    y = 430
    for i, jeton in enumerate(listes_des_jetons):
        x = 800 + i * taille
        ep = 4 if jeton == jeton_choisi else 1
        cercle(x, y, 8, couleur="black", remplissage=jeton, epaisseur=ep)

def dessine_menu():
    """Affiche l'écran d'accueil, 
        les commandes/règles et 
        le bouton pour continuer."""

    efface_tout()
    texte(500, 100, "BIENVENUE DANS LE JEU DES ANIMAUX", ancrage="center", taille=30, couleur="black")
    texte(500, 200, "vous pouvez choisir la couleur comme suit :r=rouge  v=vert  b=bleu  j=jaune", ancrage="center", couleur="black", taille=15)
    texte(500, 250, "m=marron  g=gris  o=orange  l=violet  p=rose  n=noir", ancrage="center", couleur="black", taille=15)
    texte(500, 300, "pour les animaux :c=chat s=souris e=aucun animal", ancrage="center", couleur="black", taille=15)
    texte(500, 350, "jetons : a=vert  z=gris  w=blanc ATTENTION clic droit ", ancrage="center", couleur="black", taille=15)
    texte(500, 400, "clic droit en préparation = retirer une carte", ancrage="center", couleur="black", taille=15)
    texte(500, 500, "appuyer sur continuer pour commencer le jeu BONNE CHANCE!", ancrage="center", couleur="black", taille=15)
    rectangle(400, 600, 600, 650, couleur="black", remplissage="lightgreen")
    texte(500, 625, "CONTINUER", ancrage="center", taille=15, couleur="black")
    dessine_boutons_sauvegarde()
    

def menu_choix_couleurs():
    """Affiche les couleurs sélectionnables 
        ainsi que
     les boutons CHOISIR et RANDOM."""

    efface_tout()
    texte(500, 100, "choisissez les couleurs des cartes ou random pour que le jeu choisisse automatiquement les couleurs", ancrage="center", taille=13, couleur="black")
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
    """Affiche le message de fin, 
    les scores finaux et 
    les boutons 
    RECOMMENCER et QUITTER."""

    efface_tout()
    if gagne:
        texte(500, 150, "BRAVO, vous avez gagné !", ancrage="center", taille=20, couleur="green")
    else:
        texte(500, 150, "vous avez perdu!", ancrage="center", taille=20, couleur="red")
    texte(500, 300, "score des batisseurs :" + str(scores[0]), ancrage="center", taille=20, couleur="black")
    texte(500, 350, "score des chercheurs :" + str(scores[1]), ancrage="center", taille=20, couleur="black")
    # la c'est pour que le joueur puisse quitter le jeu
    rectangle(400, 600, 600, 650, couleur="black", remplissage="red")
    texte(500, 625, "QUITTER", ancrage="center", taille=15, couleur="black")
    # la cest pour que le joueur puisse recommencer le jeu
    rectangle(400, 500, 600, 550, couleur="black", remplissage="lightblue")
    texte(500, 525, "RECOMMENCER", ancrage="center", taille=15, couleur="black")
    dessine_boutons_sauvegarde()

def recommencer_jeu():
    """Réinitialise le plateau, 
    les vies et l'avancement pour relancer
     la phase de préparation."""

    global plateau, vies, phase_du_jeu, trouvee, nb_couleurs, couleurs_choisies
    plateau = Plateau(nb_couleurs, nb_couleurs)
    vies = vies_initiales
    phase_du_jeu = "preparation...."
    trouvee = 0
    redessine_preparation()

def quitter_jeu():
    """Ferme la fenêtre du jeu."""

    ferme_fenetre()

def bouton_retourne_cartes():
    """Dessine le bouton permettant de 
    valider la préparation et 
    démarrer la recherche."""

    rectangle(50, 150, 250, 200, couleur="black", remplissage="orange")
    texte(150, 175, "retourner ", ancrage="center", taille=15, couleur="black")

def bouton_complete():
    """Dessine le bouton permettant de 
    remplir automatiquement les cases vides."""

    rectangle(260, 150, 460, 200, couleur="black", remplissage="orange")
    texte(370, 175, "completer", ancrage="center", couleur="black", taille=15)

def dessine_boutons_sauvegarde():
    """Affiche les boutons de sauvegarde 
    et de chargement adaptés
     à la phase du jeu."""
    if phase_du_jeu== "menu":
        return
    if phase_du_jeu != "choix_des_couleurs":
        rectangle(740, 20, 860, 55, couleur="black", remplissage="lightgray")
        texte(800, 37, "SAUVEGARDER", ancrage="center", taille=11, couleur="black")
    rectangle(870, 20, 970, 55, couleur="black", remplissage="lightgray")
    texte(920, 37, "CHARGER", ancrage="center", taille=11, couleur="black")
    dessine_slots()

def gerer_clic_sauvegarde(x, y):
    """Traite les clics sur SAUVEGARDER et CHARGER 
    selon la phase du jeu et le slot actif.""" 

    if phase_du_jeu== "menu":
        return False

    nom_fichier = f"slot_{slot_actuel}.json"
    if 740 <= x <= 860 and 20 <= y <= 55:
        if phase_du_jeu =="choix_des_couleurs":
            return True
        sauvegarder_partie(nom_fichier)
        texte(850, 75, "Partie sauvegardée !", ancrage="center", taille=12, couleur="green")
        return True
    if 870 <= x <= 970 and 20 <= y <= 55:
        try:
            charger_partie(nom_fichier)
            texte(850, 75, "Partie chargée !", ancrage="center", taille=12, couleur="green")
        except FileNotFoundError:
            texte(850, 75, "Aucune sauvegarde trouvée", ancrage="center", taille=12, couleur="red")
        return True
    return False

def valider_preparation():
    """Lance la phase de jeu si la grille est prête, 
    sinon affiche un message d'alerte."""

    global phase_du_jeu, animal_choisi, trouvee, nb_couleurs
    if plateau.est_pret(nb_couleurs):
        phase_du_jeu = "en cours de jeu...."
        animal_choisi = Contenu.VIDE
        for a in (Contenu.CHAT, Contenu.SOURIS):
            fait = False
            for l in range(nb_couleurs):
                for c in range(nb_couleurs):
                    carte = plateau.obtenir_carte(l, c)
                    if not fait and carte is not None and carte.contenu == a:
                        carte.retourner()
                        trouvee += 1 # pour que les deux indices soit compter 
                        fait = True
        redessine_jeu()
    else:
        texte(500, 140, "Complète d'abord toutes les cases de la grille !", ancrage="center", taille=16, couleur="red")
# celle la parce que je suis tres gentille 

def cause_erreur(ligne, colonne, animal):
    """Renvoie un message indiquant si 
    l'animal est déjà présent 
    sur la ligne ou la colonne."""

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

# Remplit automatiquement les cases vides restantes avec des cartes sans animal.
def complete():
    """Remplit les cases vides de la grille
     avec des cartes vides de couleur aléatoire."""
    if not couleurs_choisies:
        return
    for ligne in range(nb_couleurs):
        for colonne in range(nb_couleurs):
            if plateau.obtenir_carte(ligne, colonne) is None:
                couleur = random.choice(couleurs_choisies)
                carte = Carte(couleur, Contenu.VIDE)
                plateau.placer_carte(carte, ligne, colonne)

# Route le clic gauche selon la phase du jeu et les coordonnées cliquées.
def gerer_clic_gauche(ev):
    """Gère les actions du clic gauche selon
     la phase du jeu et 
     la zone cliquée elle gere aussi 
     le retournement des cartes si elle est trouvée 
     et aussi gere les vies des chercheurs ."""

    global couleur_choisie, animal_choisi, jeton_choisi, phase_du_jeu, nb_couleurs, plateau, couleurs_choisies, mode_jeton, trouvee, vies
    x = abscisse(ev)
    y = ordonnee(ev)
    if gerer_clic_slots(x, y):
        return False
    if gerer_clic_sauvegarde(x, y):
        return False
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
                texte(500, 400, "choisi un nombre de couleurs compris entres 3 et 8", ancrage="center", taille=14, couleur="red")
        if 520 <= x <= 720 and 500 <= y <= 550:
            nb_couleurs = random.randint(3, 8)
            plateau = Plateau(nb_couleurs, nb_couleurs)
            phase_du_jeu = "preparation...."
            couleurs_choisies = random.sample(listes_des_couleurs, nb_couleurs)
            couleur_choisie = couleurs_choisies[0]
            redessine_preparation()
    elif phase_du_jeu == "preparation....":
        if 50 <= x <= 250 and 150 <= y <= 200:
            valider_preparation()
        elif 260 <= x <= 460 and 150 <= y <= 200:
            complete()
            redessine_preparation()
        else:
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
            else:
                options = [Contenu.VIDE, Contenu.CHAT, Contenu.SOURIS]
                taille = 60
                couleurs_a_afficher = couleurs_choisies
                if 800 <= x < 800 + len(options) * taille and 200 <= y < 200 + len(couleurs_a_afficher) * taille:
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
                if x_jeton - 11 <= x <= x_jeton + 11 and y_jeton - 11 <= y <= y_jeton + 11:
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
                        elif not carte_choisie.retournee and animal_choisi != Contenu.VIDE:
                            juste = carte_choisie.contenu == animal_choisi #donne un boleen soit true soit false 
                            if juste and animal_choisi != Contenu.VIDE:
                                trouvee += 1
                                carte_choisie.retourner()# retourne la carte si sont contenu est trouver 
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
                                    texte(350, 160, "BIEN VU CHAMPION ", ancrage="center", taille=20, couleur="green")
                                else:
                                    texte(350, 160, "une prochaine fois peut-être !", ancrage="center", taille=20, couleur="red")
    elif phase_du_jeu == "fin":
        if 400 <= x <= 600 and 600 <= y <= 650:
            quitter_jeu()
            return True
        elif 400 <= x <= 600 and 500 <= y <= 550:
            recommencer_jeu()
    return False

# Gère le clic droit pour poser/retirer un jeton en jeu ou retirer une carte en préparation.
def gerer_clic_droit(ev):
    """Pose ou retire un jeton en cours de jeu,
     ou retire une carte en préparation."""
    x = abscisse(ev)
    y = ordonnee(ev)
    colonne = (x - 50) // taille_c()
    ligne = (y - 200) // taille_c()
    if phase_du_jeu == "en cours de jeu...." and 0 <= ligne < nb_couleurs and 0 <= colonne < nb_couleurs:
        carte_choisie = plateau.obtenir_carte(ligne, colonne)
        if carte_choisie is not None:
            if jeton_choisi in carte_choisie.jetons:
                carte_choisie.retirer_jeton(jeton_choisi)
            else:
                carte_choisie.ajouter_jetons(jeton_choisi)
            redessine_jeu()
    if phase_du_jeu == "preparation...." and 0 <= ligne < nb_couleurs and 0 <= colonne < nb_couleurs:
        plateau.retire_carte(ligne, colonne)
        redessine_preparation()
