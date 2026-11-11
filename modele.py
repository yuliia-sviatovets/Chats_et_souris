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
            jeton (Jeton): couleur du jeton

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
        >>> carte.retournee = True
        >>> carte. ajouter_jetons("blanc")
        False
        """
        
        if self.retournee:
            return False

        if jeton not in JETONS_AUTORISES:
            return False

        if jeton in self.jetons:
            return False

        self.jetons.add(jeton)
        return True

    def  retirer_jeton(self, jeton: Jeton) -> bool:
        """_summary_

        Args:
            jeton (Jeton): Couleur du jeton

        Returns:
            bool: True si le jeton a ete retire, False si le jeton n`est pas sur la carte

        >>> carte = Carte("rouge", "chat")
        >>> carte.ajouter_jetons("vert")
        True
        >>> carte.retirer_jeton("vert")
        True
        >>> carte.retirer_jeton("vert")
        False
        """

        if jeton not in self.jetons:
            return False

        self.jetons.remove(jeton)
        return True

# ===================================================================================================================================================================
# FONCTIONS POUR LES PILES
# ===================================================================================================================================================================

def couleur_aleatoire(generateur: Optional[Random] = None) -> str:
    """_summary_

    Args:
        generateur (Optional[Random], optional): Generateur aleatoir facultatif. Defaults to None.

    Returns:
        str: Une couleur choisie aleatoirement

    >>> couleur_aleatoire(Random(1)) in COULEURS_DISPONIBLES
    True
    """
    if generateur is None:
        generateur = Random()

    return generateur.choice(COULEURS_DISPONIBLES)


def creer_piles(
    nb_couleurs: int,
    generateur: Optional[Random] = None
) -> Dict [srt, List[Carte]]:
    """_summary_

    Args:
        nb_couleurs (int): Nombre de couleurs a utiliser
        generateur (Optional[Random], optional): utilise por melanger les cartes

    Raises:
        ValueError: si le nombre de couleurs est invalide

    Returns:
        Dict [srt, List[Carte]]: Dictionnaire associant chaque couleur a sa propre pile de cartes. Chaque pile contient une carte avec un chat, une carte avec 
        une souris et les autres cartes vides.
    """
    if nb_couleurs < 2 or nb_couleurs > len(COULEURS_DISPONIBLES):
        raise ValueError("Le nombre de couleurs est invalide")

    if generateur is None:
        generateur = Random()

    couleurs = generateur.sample(COULEURS_DISPONIBLES, nb_couleurs)

    piles: Dicte[str, List[Carte]] = {}

    for couleur in couleurs:
        cartes = [
            Carte(couleur, "chat"),
            Carte(couleur, "souris")
        ]

        for _ in range(nb_couleurs - 2):
            cartes.append(Carte(couleur, "vide"))

        generateur.suffle(cartes)
        piles[couleur] = cartes

    return piles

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

    def position_valide(self, ligne: int, colonne: int) -> bool:
        """_summary_

        Args:
            ligne (int): Numero de a ligne
            colonne (int): Numero de la colonne

        Returns:
            bool: True si la position est valide, False sinon

        >>> plateau = Plateau(2, 4)
        >>> plateau.position_valide(0, 0)
        True
        >>> plateau.position_valide(1, 3)
        True
        >>> plateau.position_valide(2, 0)
        False
        >>> plateau.position_valide(0,4)
        False
        """
        return (0 <= ligne < self.nb_lignes and 0<= colonne < self.nb_colonnes)
    

    def obtenir_carte(
        self, 
        ligne: int,
        colonne: int
    ) -> Optional[Carte]:
        """_summary_

        Args:
            ligne (int): Numero de la ligne
            colonne (int): Numero de la colonne

        Returns:
            Optional[Carte]: LA carte ou None si la position est invalide ou si la case est vide

        >>> plateau = Plateau(2, 2)
        >>> plateau.obtenir_carte(0, 0) is None
        True
        """
        if not self.position_valide(ligne, colonne):
            return None

        return self.grille[ligne][colonne]

    def sont_adjacentes():
        pass








# ================================================
# TESTS DOCTEST
# ==============================================================

if __name__=="__main__":
    import doctest 
    doctest.testmod()