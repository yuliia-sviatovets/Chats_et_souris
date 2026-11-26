from fltk import *

long = 1000
cree_fenetre(long , long)# les trucs entre parentheses sont les dimentions de la fenêtre
marge = (long-5*80)//2
palettes = ["red", "green", "blue", "yellow", "marron", "grey", "orange", "violet", "pink", "black"]
couleurs = [["white"]*5 for i in range(5)]#elles sont toutes blanches au debut
objet=[[None]*5 for i in range(5)]
couleur_choisie = "red"
vies=5
animal_choisi = None
phase_du_jeu = "menu"
trouvee=0
case_trouvees=[]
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
            if objet[ligne][colonne] is not None and phase_du_jeu=="preparation...." or (ligne,colonne) in case_trouvees:
                texte(x+40,y+40, objet[ligne][colonne], ancrage = "center",taille=14, couleur ="black")

def dessine_menu():
    efface_tout()
    texte(500,100,"BIENVENUE DANS LE JEU DES ANIMAUX", ancrage = "center", taille = 30, couleur = "black")
    texte(500,200,"vous pouvez choisir la couleur comme suit :r=rouge  v=vert  b=bleu  j=jaune", ancrage = "center",couleur = "black",taille=15)
    texte(500,250,"m=marron  g=gris  o=orange  l=violet  p=rose  n=noir", ancrage = "center",couleur = "black",taille=15)
    texte(500,300,"pour les animeaux :c=chat s=souris e=aucun animal",ancrage = "center",couleur = "black",taille=15)
    texte(500,500, "appuyer sur continuer pour commencer le jeu BONNE CHANCE!",ancrage = "center",couleur = "black",taille=15)
    rectangle(400,600,600,650,couleur="black", remplissage="lightgreen")
    texte(500,625,"CONTINUER", ancrage = "center",taille=15, couleur ="black")
dessine_menu()
while True:# attend "que l'utilisateur ferme la fenêtre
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
        if phase_du_jeu=="menu" and 400<=x<=600 and 600<=y<=650:
            phase_du_jeu = "preparation...."
            efface_tout()
            dessine_grille()
        else:

            colonne = (x-marge)//80
            ligne = (y-marge)//80
            if 0<=ligne<5 and 0<=colonne<5:
                if (animal_choisi is None or not deja_la(animal_choisi,couleur_choisie))and phase_du_jeu=="preparation....":
                    couleurs[ligne][colonne] = couleur_choisie
                    objet[ligne][colonne] = animal_choisi
                    dessine_grille()
                if phase_du_jeu=="en cours de jeu....":
                    efface_tout()
                    dessine_grille()
                
                    if objet[ligne][colonne] == animal_choisi:
                        texte(300,200,"Bravo ! Vous avez trouvé un animal !",ancrage= "center",taille=20,couleur="green")
                        case_trouvees.append((ligne,colonne))
                        trouvee +=1
                    else: 
                        vies -=1
                        if vies ==0:
                            texte(300,200,"vous avez perdu!", ancrage="center",taille=20,couleur="red")
                            phase_du_jeu = "fin"
                        else:
                            texte(300,200,"une prochaine fois peut-être !",ancrage= "center",taille=20,couleur="red")   
                        texte(300,250,"il vous reste "+str(vies)+" vies",ancrage= "center",taille=20,couleur="black")           

    mise_a_jour()
ferme_fenetre()

