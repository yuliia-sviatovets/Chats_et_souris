from fltk import*
import jeu 
def main():
    cree_fenetre(jeu.long,jeu.long)
    jeu.dessine_menu()
    while True:
        ev = attend_ev()
        if type_ev(ev) == "Quitte":
            break

    # ----- touches -----
        if type_ev(ev) == "Touche":
            t = touche(ev)
            if t in jeu.touches_couleurs and jeu.touches_couleurs[t]in jeu.couleurs_choisies:
                jeu.couleur_choisie = jeu.touches_couleurs[t]
            elif t in jeu.touches_animeaux:
                jeu.animal_choisi = jeu.touches_animeaux[t]
            elif t in jeu.touches_jetons:
                jeu.jeton_choisi = jeu.touches_jetons[t]
            elif t == "f" and jeu.phase_du_jeu == "preparation....":
                jeu.valider_preparation()
        

    # ----- clic gauche -----
        if type_ev(ev) == "ClicGauche":
            if jeu.gerer_clic_gauche(ev):
                break

    # ----- clic droit (jetons) -----
        if type_ev(ev) == "ClicDroit":
            jeu.gerer_clic_droit(ev)
        
        mise_a_jour()

main()