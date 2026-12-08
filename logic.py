import random
from model import Carte, Contenu, Jeton, Plateau


# ====================================================================
# CONSTANTE
# ====================================================================
ANNONCES_VALIDES = (Contenu.CHAT, Contenu.SOURIS, Contenu.VIDE)


# ===================================================================
# REPARTITION DES JOUERS
# ===================================================================


# def joueur_suivant(joueur_actuel: int, nb_joueurs: int) -> int:
#     if nb_joueurs <= 1:
#         return 1
#     if joueur_actuel >= nb_joueurs:
#         return 1
#     return joueur_actuel + 1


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
