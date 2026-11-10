######################################################################
#                        AP1 - 2024 - TP fltk                        #
######################################################################

import fltk

#--Constantes------------------
LARG = 800 #Largeur de la fenêtre
HAUT = 600 #Hauteur de la fenêtre
TAILLE = 8 #Nombre de lignes et de colonnes de la grille
TAILLE_CEL = 50 #Taille d'une cellule en pixels
X_OFFSET = 100 # décallage gauche - min 30 pour afficher les références
Y_OFFSET = 50 # décallage droite - min 30
#------------------------------

def show_cadres_textes():
    """
    Construit les cadres pour l'affichage des coordonnées d'un pixel et des références d'une cellule
    """
    #---Cadre pour afficher les coordonnées d'un pixel
    fltk.texte(fltk.largeur_fenetre() - 200, 100, "coord :", taille = 12)
    fltk.rectangle(fltk.largeur_fenetre() - 210, 80, fltk.largeur_fenetre() - 20, 150)
    
    #---Cadre pour afficher les références d'une cellule
    fltk.texte(fltk.largeur_fenetre() - 200, 200, "refs :", taille = 12, couleur = 'red')
    fltk.rectangle(fltk.largeur_fenetre() - 210, 180, fltk.largeur_fenetre() - 20, 250, couleur = 'red')


def show_grid_with_marks(nb_cel, taille_cel, x_offset, y_offset):
    """
    Affiche une grille carrée avec des marques de repérage.
    
    :param nb_cel: (int) nombre de colonnes et nombre de cellules par ligne
    :param taille_cel: (int) taille d'une cellule en pixels
    :param x_offset: (int) décalage, en pixels, par rapport au bord gauche de la fenêtre
    :param y_offset: (int) décalage, en pixels, par rapport au bord supérieur de la fenêtre
    
    :return: None
    """
    x, y = 10, 10 #position du coin
    #----Affichage des légendes 
    fltk.ligne(x_offset - 30, y_offset - 30, x_offset, y_offset, couleur = 'red')
    fltk.texte(x_offset - 20, y_offset - 12, "li", couleur = 'red', taille=10)
    fltk.texte(x_offset - 16, y_offset - 30, "col", couleur = 'red', taille=10)

    #----Affichage des références de cellule
    for i in range(nb_cel) :
        fltk.texte(x_offset + taille_cel/3 + i * taille_cel, y_offset - 24, i, taille = 16, couleur = 'red')
        fltk.texte(x_offset - 20 , y_offset + taille_cel/3 + i * taille_cel, i, taille = 16, couleur = 'red')
    
    for i in range(nb_cel + 1) :
        #----Affichage des lignes
        fltk.ligne(x_offset + i*taille_cel, y_offset, x_offset + i*taille_cel, y_offset + nb_cel*taille_cel, couleur = 'blue')
        fltk.ligne(x_offset, y_offset + i*taille_cel, x_offset + nb_cel*taille_cel, y_offset + i*taille_cel, couleur = 'blue')



#---Programme principal--------------
if __name__ == "__main__":

    fltk.cree_fenetre(LARG, HAUT)
    fltk.repere(50) # Affichage d'un repère
    
    show_grid_with_marks(TAILLE, TAILLE_CEL, X_OFFSET, Y_OFFSET)
    show_cadres_textes()

    fltk.attend_fermeture()
    