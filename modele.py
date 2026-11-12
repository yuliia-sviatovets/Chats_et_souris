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

    def sont_adjacentes(
        self, ligne_1: int, colonne_1: int, ligne_2: int, colonne_2: int
    ) -> bool:
        """ "Verifie si deux positions sont adjacentes, diagonales comprises

        Returns:
            bool: True si les positions sont voisines

        >>> plateau = Plateau(3, 3)
        >>> plateau.sont_adjacentes(0, 0, 0, 1)
        True
        >>> plateau.sont_adjacentes(0, 0, 1, 1)
        True
        >>> plateau.sont_adjacentes(0, 0, 2, 2)
        False
        """
        return max(abs(ligne_1 - ligne_2), abs(colonne_1 - colonne_2)) == 1

    def verifier_placement(self, carte: Carte, ligne: int, colonne: int) -> bool:
        """Verifie si une carte peut etre placee a une position donnee

        Regles:
        - La position doit etre valide et libre
        - Deux chats ne peuvent pas partager une ligne ou une colonne
        - Deux souris ne peuvent pas partager une ligne ou une colonne
        - Le chat et la souris de meme couleur ne peuvent pas etre adjacents


        Returns:
            bool: True si le placement est autorise, False sinon
        """
        if not self.position_valide(ligne, colonne):
            return False

        if self.gralle[ligne][colonne] is not None:
            return False

        if carte is None:
            return False

        for i in range(self.nb_lignes):
            for j in range(self.nb_colonnes):
                carte_existante = self.grille[i][j]

                if carte_existante is None:
                    continue

                # Deux chats ne peuvent pas etre a la meme ligne ou colonne
                if carte.contenu == "chat" and carte_existante.contenu == "chat":
                    if ligne == i or colonne == j:
                        return False

                # Deux souris ne peuvent pas partager une ligne ou une colonne
                if carte.contenu == "souris" and carte_existante.contenu == "souris":
                    if ligne == i or colonne == j:
                        return False

                # Le chat et la souris de meme couleur ne peuvent pas etre adjacents
                if (
                    carte.couleur == carte_existante.couleur
                    and {carte.contenu, carte_existante.contenu} == {"chat", "souris"}
                    and self.sont_adjacentes(ligne, colonne, i, j)
                ):
                    return False

        return True

    def placer_carte(self, carte: Carte, ligne: int, colonne: int) -> bool:
        """ "Place une carte sur le plateau si le placement est autorise

        Returns:
            bool: True si la carte a ete placee, False sinon
        """
        if not self.verifier_placement(carte, ligne, colonne):
            return False

        self.grille[ligne][colonne] = carte
        return True

    def retire_carte(self, ligne: int, colonne: int):
        """Retire une carte du plateau

        Returns:
           Carte ou None: La carte retiree ou None si la case est invalide ou vide.
        """
        if not self.position_valide(ligne, colonne):
            return None

        carte = self.grille[ligne][colonne]
        self.grille[ligne][colonne] = None

        return carte

    def compter_cartes(self) -> int:
        """Compte le nombre de ca9rtes presentes sur le plateau

        Returns:
            int: Nombre de cartes
        """
        compteur = 0

        for ligne in self.grille:
            for carte in ligne:
                if carte is not None:
                    compteur += 1

        return compteur

        def nombre_cartes_correct(self, nb_couleurs: int) -> bool:
            """Verifie si le plateau contient le nombre attendu de cartes

            Returns:
                bool: True si le nombre de cartes est correct
            """
            return self.compter_cartes() == nb_couleurs**2

        def est_complet(self) -> bool:
            """Verifie si toutes les cases du plateau sont occupees

            Returns:
                bool: True si toutes les cases contiennent une carte
            """
            return self.compter_cartes() == (self.nb_lignes * self.nb_colonnes)


# ===============================================================================================================================================
# TESTS DOCTEST
# ===============================================================================================================================================

if __name__ == "__main__":
    import doctest

    doctest.testmod()
