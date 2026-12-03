ANNONCES_VALIDES = ("chat", "souris", "vide")


def joueur_suivant(joueur_actuel, nb_joueurs):
    """Retourne le numero du prochain joueur proposant un defi (1 a nb_joueurs)."""
    if nb_joueurs <= 1:
        return 1
    return (joueur_actuel % nb_joueurs) + 1


def _dimensions_plateau(plateau, taille=None):
    """Recupere (nb_lignes, nb_colonnes) du plateau de maniere compatible."""
    if taille is not None:
        return taille, taille
    nb_l = getattr(plateau, "nb_lignes", None)
    nb_c = getattr(plateau, "nb_colonnes", None)
    if nb_l is not None and nb_c is not None:
        return nb_l, nb_c
    if nb_l is not None:
        return nb_l, nb_l
    return 5, 5


def devoile_depart(plateau, taille=None):
    """Revele un chat et une souris au debut du defi."""
    nb_l, nb_c = _dimensions_plateau(plateau, taille)
    devoiles = []
    for animal in ("chat", "souris"):
        trouve = False
        for l in range(nb_l):
            for c in range(nb_c):
                carte = plateau.obtenir_carte(l, c)
                if (
                    not trouve
                    and carte is not None
                    and not carte.retournee
                    and carte.contenu == animal
                ):
                    carte.retourner()
                    devoiles.append((l, c, carte))
                    trouve = True
    return devoiles


def compte_animaux(plateau, taille=None):
    """Retourne (animaux_trouves, total_animaux) sur le plateau."""
    nb_l, nb_c = _dimensions_plateau(plateau, taille)
    trouves = 0
    total = 0
    for l in range(nb_l):
        for c in range(nb_c):
            carte = plateau.obtenir_carte(l, c)
            if carte is not None and carte.contenu != "vide":
                total += 1
                if carte.retournee:
                    trouves += 1
    return trouves, total


def valider_selection(plateau, l, c, annonce=None):
    """Verifie si une case non retournee et eventuellement une annonce sont valides."""
    if annonce is not None and annonce not in ANNONCES_VALIDES:
        return False, "annonce_invalide"

    carte = plateau.obtenir_carte(l, c)
    if carte is None:
        return False, "case_vide"
    if carte.retournee:
        return False, "deja_retournee"

    return True, "ok"


def joue_carte(plateau, l, c, annonce):
    """Retourne la carte (l, c) et compare son contenu a l'annonce ('chat', 'souris', 'vide')."""
    valide, raison = valider_selection(plateau, l, c, annonce)
    if not valide:
        if raison == "annonce_invalide":
            return "annonce_invalide"
        return "ignoree"

    carte = plateau.obtenir_carte(l, c)
    carte.retourner()
    if carte.contenu == annonce:
        return "juste"
    return "fausse"


def bascule_jeton(plateau, l, c, jeton):
    """Ajoute ou retire un jeton sur une carte non retournee."""
    carte = plateau.obtenir_carte(l, c)
    if carte is None or carte.retournee:
        return False

    if jeton in carte.jetons:
        return carte.retirer_jeton(jeton)
    return carte.ajouter_jetons(jeton)


def fin_de_partie(plateau, vies, taille=None):
    """Retourne 'perdu' si plus de vies, 'gagne' si tous les animaux sont trouves, sinon None."""
    if vies <= 0:
        return "perdu"
    trouves, total = compte_animaux(plateau, taille)
    if total > 0 and trouves == total:
        return "gagne"
    return None


def points(resultat, vies_restantes, vies_initiales, nb_equipe):
    """Retourne (points_equipe, points_createur_defi) selon les regles officielles."""
    if resultat == "gagne":
        return vies_restantes, 0
    return 0, vies_initiales * nb_equipe