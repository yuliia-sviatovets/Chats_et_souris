from dataclasses import dataclass, field
from random import  Random
from typing import Dict, List, Optional, Set, Tuple, Literal


# ===================================================================================================================================================================
# CONSTANTES ET TYPES
# ===================================================================================================================================================================

Contenu = Literal["vide", "chat", "souris"]
Jeton = Literal["vert", "gris", "blanc"]

VIES_INITIALS = 5

JETONS_AUTORISES: List[Jeton] = ["vert", "gris", "blanc"]

COULEURS_DISPONIBLES = [
    "rouge", "bleu", "jaune", "vert", "violet", 
    "orange", "rose", "gris", "marron", "noir" 
]


# ===================================================================================================================================================================
# CLASSE CARTE
# ===================================================================================================================================================================

@dataclass
class Carte:
    """_summary_
    Represente une carte du jeu.
    """

    couleur: str
    contenu: Contenu
    retournee: bool = False
    jetons: Set[Jeton] = field(default_factory=set)

    def ajouter_jetons(self, jeton: Jeton) -> bool:
        """_summary_

        Args:
            jetons (Jeton): couleur du jeton

        Returns:
            - True si le jeton a ete ajoute
            - False si le jeton existe deja ou n`est pas autorise

         >>> carte = Carte("rouge", "chat")
         >>> carte.ajouter_jetons("vert")
         True
         >>> carte.ajouter_jetons("vert")
         False
         >>> carte.ajouter_jetons("gris")
         True
         >>> sorted(carte.jetons)
         ['gris', 'vert']
        """

        if jeton not in JETONS_AUTORISES:
            return False

        if jeton in self.jetons:
            return False

        self.jetons.add(jeton)
        return True

def couleur_aleatoire() -> str:                 #fonction pour choisir une couleur
    """_summary_

    Returns:
        str: Une couleur choisie aleatoirement.


    >>> couleur_aleatoire() in COULEURS_DISPONIBLES
    True
    """
    return Random().choice(COULEURS_DISPONIBLES)

# ===================================================================================================================================================================
# CLASSE PLATEAU
# ===================================================================================================================================================================

class Plateau:
    """_summary_
      Represente le plateau de jeu sous forme de grille
    """
    def __init__(
        self,
        nb_lignes: int,
        nb_colonnes: Optional[int] = None
    ) -> None:
        """_summary_

        Args:
            nb_lignes (int): Nombre de lignes.
            nb_colonnes (Optional[int]): Nombre de colonnes

        >>> Plateau (2, 4).nb_colonnes
        4
        """

        if nb_colonnes is None:
            nb_colonnes = nb_lignes

        if nb_lignes <= 0 or nb_colonnes <= 0:
            raise ValueError( "Le nombre de ligne et de colonnes doit etre positif.")

        self.nb_lignes: int = nb_lignes
        self.nb_colonnes: int = nb_colonnes

        self.grille: List[List[Optional[Carte]]] = [
            [None for _ in range(nb_colonnes)]
            for _ in range(nb_lignes)
        ]









# ================================================
# TESTS DOCTEST
# ==============================================================

if __name__=="__main__":
    import doctest 
    doctest.testmod()