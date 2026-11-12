from dataclasses import dataclass, field
from random import Random
from typing import Literal

# ===================================================================================================================================================================
# CONSTANTES ET TYPES
# ===================================================================================================================================================================

Contenu = Literal["vide", "chat", "souris"]
Jeton = Literal["vert", "gris", "blanc"]

VIES_INITIALS = 5

JETONS_AUTORISES = ["vert", "gris", "blanc"]

# couleurs pour les cartes
COULEURS_DISPONIBLES = [
    "rouge",
    "bleu",
    "jaune",
    "vert",
    "violet",
    "orange",
    "rose",
    "gris",
    "marron",
    "noir",
]


# ===================================================================================================================================================================
# CLASSE CARTE
# ===================================================================================================================================================================


@dataclass
class Carte:
    """Represente une carte du jeu"""

    couleur: str
    contenu: Contenu
    retournee: bool = False
    jetons: [Jeton] = field(
        default_factory=set
    )  # Ensemble des jetons de la carte, sans doublons

    def ajouter_jetons(self, jeton: Jeton) -> bool:
        """Ajoute un jeton sur la carte si elle n'est pas retournee

        Args:
            jeton (Jeton): couleur du jeton

        Returns:
            bool: True si le jeton a ete ajoute, False sinon

        >>> carte = Carte("rouge", "chat")
        >>> carte.ajouter_jetons("vert")
        True
        >>> carte.ajouter_jetons("vert")
        False
        >>> carte.ajouter_jetons("gris")
        True
        >>> carte.retournee = True
        >>> carte.ajouter_jetons("blanc")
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

    def retirer_jeton(self, jeton: Jeton) -> bool:
        """Retire un jeton de la carte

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


def couleur_aleatoire(generateur: [Random] = None) -> str:
    """Choisit une couleur aleatoire parmi les couleurs disponibles

    Args:
        generateur: Generateur aleatoir facultatif. Defaults to None.

    Returns:
        str: Une couleur choisie aleatoirement

    >>> couleur_aleatoire(Random(1)) in COULEURS_DISPONIBLES
    True
    """
    if generateur is None:
        generateur = Random()

    return generateur.choice(COULEURS_DISPONIBLES)


# Проверяет количество цветов.
# Выбирает нужное количество разных цветов.
# Создаёт для каждого цвета одну карту chat.
# Создаёт одну карту souris.
# Добавляет N - 2 карт vide.
# Перемешивает карты внутри каждой стопки.
# Возвращает словарь со стопками.
def creer_piles(nb_couleurs: int, generateur: [Random] = None) -> dict:
    """Cree une pile de cartes pour chaque couleur choisie

    Args:
        nb_couleurs (int): Nombre de couleurs a utiliser
        generateur (Optional[Random], optional): utilise por melanger les cartes

    Raises:
        ValueError: si le nombre de couleurs est invalide

    Returns:
        dict: Dictionnaire associant chaque couleur a sa propre pile de cartes. Chaque pile contient une carte avec un chat, une carte avec
        une souris et les autres cartes vides.
    >>> piles = creer_piles(3, Random(1))
    >>> len(piles)
    3
    >>> len(piles[piles.keys())[0]])
    3
    >>> piles = creer_piles(2, Random(1))
    >>> len(piles)
    2
    """
    if nb_couleurs < 2 or nb_couleurs > 5:
        raise ValueError("Le nombre de couleurs doit etre compris entre 2 et 5")

    if generateur is None:
        generateur = Random()

    couleurs = generateur.sample(COULEURS_DISPONIBLES, nb_couleurs)

    piles = {}

    for couleur in couleurs:
        cartes = [Carte(couleur, "chat"), Carte(couleur, "souris")]

        for _ in range(nb_couleurs - 2):
            cartes.append(Carte(couleur, "vide"))

        generateur.suffle(
            cartes
        )  # shuffle — метод генератора случайных чисел, который перемешивает элементы списка прямо на месте.
        piles[couleur] = cartes

    return piles


# ===================================================================================================================================================================
# CLASSE PLATEAU
# ===================================================================================================================================================================


class Plateau:
    """Represente le plateau de jeu sous forme de grille"""

    def __init__(self, nb_lignes: int, nb_colonnes: [int] = None) -> None:
        """Initialise un plateau vide

        Args:
            nb_lignes (int): Nombre de lignes.
            nb_colonnes (int): Nombre de colonnes
                Si aucune valeur n'est donnee, le plateau est carre

        Raises:
            ValueError: Si les dimensions sont invalides.

        >>> plateau = Plateau(2, 4)
        >>> plateau.nb_lignes
        2
        >>> plateau.nb_colonnes
        4
        >>> plateau = Plateau(3)
        >>> plateau.nb_colonnes
        3
        """

        if nb_colonnes is None:
            nb_colonnes = nb_lignes

        if nb_lignes < 3 or nb_colonnes < 3 or nb_lignes > 5 or nb_colonnes > 5:
            raise ValueError(
                "Le nombre de ligne et de colonnes doit etre plus que 3 et moins que 6."
            )

        self.nb_lignes = nb_lignes
        self.nb_colonnes = nb_colonnes

        self.grille = [[None for _ in range(nb_colonnes)] for _ in range(nb_lignes)]

    def position_valide(self, ligne: int, colonne: int) -> bool:
        """Verifie si une position appartient au plateau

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
        return 0 <= ligne < self.nb_lignes and 0 <= colonne < self.nb_colonnes

    def obtenir_carte(self, ligne: int, colonne: int) -> [Carte]:
        """Retourne la carte situee a une position donnee

        Args:
            ligne (int): Numero de la ligne
            colonne (int): Numero de la colonne

        Returns:
            Carte ou None: La carte ou None si la position est invalide ou vide.

        >>> plateau = Plateau(2, 2)
        >>> plateau.obtenir_carte(0, 0) is None
        True
        >>> plateau.obtenir_carte(5, 5) is None
        True
        """
        if not self.position_valide(ligne, colonne):
            return None

        return self.grille[ligne][colonne]

    def sont_adjacentes():
        pass


# ===============================================================================================================================================
# TESTS DOCTEST
# ===============================================================================================================================================

if __name__ == "__main__":
    import doctest

    plateau = Plateau(6, 4)

    print(plateau.nb_lignes)
    print(plateau.nb_colonnes)
    print(plateau.grille)
    doctest.testmod()
