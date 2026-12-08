import random
from model import Carte, Contenu, Jeton, Plateau


# ====================================================================
# CONSTANTE
# ====================================================================
ANNONCES_VALIDES = (Contenu.CHAT, Contenu.SOURIS, Contenu.VIDE)


# ===================================================================
# REPARTITION DES JOUERS
# ===================================================================


def repartir_joueurs(
    joueurs: list[str], mode: str, equipe_proposante: list[str] | None = None
) -> tuple[list[str], list[str]]:

    if len(joueurs) < 2:
        raise ValueError("IL faut au moins 2 joueurs")

    if len(joueurs) != len(set(joueurs)):
        raise ValueError("Les noms doivent etre uniques")

    taille = len(joueurs) // 2

    if mode == "aleatoire":
        repartir_joueurs = joueurs[:]

        if len(joueurs) % 2 == 1:
            dernier_joueur = repartir_joueurs.pop()
        else:
            dernier_joueur = None

        random.shuffle(repartir_joueurs)

        equipe_proposante = repartir_joueurs[:taille]
        equipe_challengers = repartir_joueurs[taille:]

        if dernier_joueur is not None:
            equipe_challengers.append(dernier_joueur)

    elif mode == "manuel":
        if equipe_proposante is None:
            raise ValueError("Il faut choisir la premiere equipe")

        if len(equipe_proposante) != taille:
            raise ValueError("Le nombre de joueurs est incorrect")

        if len(equipe_proposante) != len(set(equipe_proposante)):
            raise ValueError("Un jouer ne peut pqs etre choisi deux fois")

        for joueur in equipe_proposante:
            if joueur not in joueurs:
                raise ValueError("Ce joueur n`existe pas")

        if len(joueurs) % 2 == 1 and joueurs[-1] in equipe_proposante:
            raise ValueError("Le dernier jouere doit chercher les animaux")

        equipe_proposante = equipe_proposante[:]
        equipe_challengers = []

        for joueur in joueurs:
            if joueur not in equipe_proposante:
                equipe_challengers.append(joueur)

    else:
        raise ValueError("Mode inconnu")

    return equipe_proposante, equipe_challengers


# ==================================================================
# JOUEUR SUIVANT
# ==================================================================


def joueur_suivant(joueur_actuel: int, joueur_suivant: int, joueurs: list[str]) -> str:

    if len(joueurs) == 0:
        raise ValueError("L`equipe esy vide")

    if joueur_actuel not in joueurs:
        raise ValueError("Ce joueur n'appartient pas a l'equipe")

    indice: int = joueurs.index(joueur_actuel)
    indice_suivant: int = (indice + 1) % len(joueurs)

    return joueurs[indice_suivant]


# =============================================================
# DEBUT DU DEFI
# ==========================================================


# def devoile_depart(plateau: model.Plateau) -> list:
#     devoiles = []
#     for animal in ("chat", "souris"):
#         trouve = False
#         for l in range(plateau.nb_lignes):
#             for c in range(plateau.nb_colonnes):
#                 carte = plateau.obtenir_carte(l, c)
#                 if (
#                     not trouve
#                     and carte is not None
#                     and not carte.retournee
#                     and carte.contenu == animal
#                 ):
#                     carte.retourner()
#                     devoiles.append((l, c, carte))
#                     trouve = True
#     return devoiles


# def compte_animaux(plateau: model.Plateau) -> tuple[int, int]:
#     trouves = 0
#     total = 0
#     for l in range(plateau.nb_lignes):
#         for c in range(plateau.nb_colonnes):
#             carte = plateau.obtenir_carte(l, c)
#             if carte is not None and carte.contenu != "vide":
#                 total += 1
#                 if carte.retournee:
#                     trouves += 1
#     return trouves, total


# def valider_selection(
#     plateau: model.Plateau, l: int, c: int, annonce: str
# ) -> tuple[bool, str]:
#     if annonce not in ANNONCES_VALIDES:
#         return False, "annonce_invalide"

#     carte = plateau.obtenir_carte(l, c)
#     if carte is None:
#         return False, "case_vide"
#     if carte.retournee:
#         return False, "deja_retournee"

#     return True, "ok"


# def joue_carte(plateau: model.Plateau, l: int, c: int, annonce: str) -> str:
#     valide, raison = valider_selection(plateau, l, c, annonce)
#     if not valide:
#         if raison == "annonce_invalide":
#             return "annonce_invalide"
#         return "ignoree"

#     carte = plateau.obtenir_carte(l, c)
#     carte.retourner()
#     if carte.contenu == annonce:
#         return "juste"
#     return "fausse"


# def bascule_jeton(plateau: model.Plateau, l: int, c: int, jeton: model.Jeton) -> bool:
#     carte = plateau.obtenir_carte(l, c)
#     if carte is None or carte.retournee:
#         return False

#     if jeton in carte.jetons:
#         return carte.retirer_jeton(jeton)
#     return carte.ajouter_jetons(jeton)


# def fin_de_partie(plateau: model.Plateau, vies: int) -> str | None:
#     if vies <= 0:
#         return "perdu"
#     trouves, total = compte_animaux(plateau)
#     if total > 0 and trouves == total:
#         return "gagne"
#     return None


# def points(
#     resultat: str, vies_restantes: int, vies_initiales: int, nb_equipe: int
# ) -> tuple[int, int]:
#     if resultat == "gagne":
#         return vies_restantes, 0
#     if resultat == "perdu":
#         return 0, vies_initiales * nb_equipe
#     raise ValueError("resultat doit etre 'gagne' ou 'perdu'")
