from dataclasses import dataclass, field
from random import Random
from typing import Literal

# ===================================================================================================================================================================
# CONSTANTES ET TYPES
# ===================================================================================================================================================================

Contenu = Literal["vide", "chat", "souris"]
Jeton = Literal["vert", "gris", "blanc"]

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
    >>> pile = next(iter(piles.values()))
    >>> len(pile)
    3
    >>> sum(carte.contenu == "chat" for carte in pile)
    1
    >>> sum(carte.contenu == "souris" for carte in pile)
    1
    >>> sum(carte.contenu == "vide" for carte in pile)
    1
    >>> piles = creer_piles(4, Random(1))
    >>> len(piles)
    4
    >>> len(next(iter(piles.values())))
    4
    >>> creer_piles(6, Random(1))
    Traceback (most recent call last):
    ...
    ValueError: Le nombre de couleurs doit etre compris entre 3 et 5
    """
    if nb_couleurs < 3 or nb_couleurs > 5:
        raise ValueError("Le nombre de couleurs doit etre compris entre 3 et 5")

    if generateur is None:
        generateur = Random()

    couleurs = generateur.sample(COULEURS_DISPONIBLES, nb_couleurs)

    piles = {}

    for couleur in couleurs:
        cartes = [Carte(couleur, "chat"), Carte(couleur, "souris")]

        for _ in range(nb_couleurs - 2):
            cartes.append(Carte(couleur, "vide"))

        generateur.shuffle(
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
            ValueError: Le nombre de ligne et de colonnes doit etre plus que 3 et moins que 6

        >>> plateau = Plateau(3, 4)
        >>> plateau.nb_lignes
        3
        >>> plateau.nb_colonnes
        4
        >>> plateau = Plateau(3)
        >>> plateau.nb_colonnes
        3
        >>> Plateau(2, 4)
        Traceback (most recent call last):
        ...
        ValueError: Le nombre de ligne et de colonnes doit etre plus que 3 et moins que 6
        """

        if nb_colonnes is None:
            nb_colonnes = nb_lignes

        if nb_lignes < 3 or nb_colonnes < 3 or nb_lignes > 5 or nb_colonnes > 5:
            raise ValueError(
                "Le nombre de ligne et de colonnes doit etre plus que 3 et moins que 6"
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

         >>> plateau = Plateau(3, 4)
         >>> plateau.position_valide(0, 0)
         True
         >>> plateau.position_valide(1, 3)
         True
         >>> plateau.position_valide(3, 0)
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

        >>> plateau = Plateau(3, 3)
        >>> plateau.obtenir_carte(0, 0) is None
        True
        >>> plateau.obtenir_carte(5, 5) is None
        True
        >>> carte = Carte("rouge", "chat")
        >>> plateau.placer_carte(carte, 0, 0)
        True
        >>> plateau.obtenir_carte(0, 0) == carte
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
        >>> plateau.sont_adjacentes(1, 1, 1, 1)
        False
        """
        return max(abs(ligne_1 - ligne_2), abs(colonne_1 - colonne_2)) == 1

    def verifier_placement(self, carte: Carte, ligne: int, colonne: int) -> bool:
        """Verifie si une carte peut etre placee a une position donnee

        Regles:
        - La position doit etre valide et libre
        - Deux chats ne peuvent pas partager une ligne ou une colonne
        - Deux souris ne peuvent pas partager une ligne ou une colonne
        - Deux chats de meme couleur ne peuvent pas etre places
        - Deux souris de meme couleur ne peuvent pas etre placees
        - Le chat et la souris de meme couleur ne peuvent pas etre adjacents

        Returns:
            bool: True si le placement est autorise, False sinon
        """
        if not self.position_valide(ligne, colonne):
            return False

        if self.grille[ligne][colonne] is not None:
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

                # Un chat ou une souris de meme couleur ne peut pas etre repete
                if (
                    carte.couleur == carte_existante.couleur
                    and carte.contenu == carte_existante.contenu
                    and carte.contenu in ("chat", "souris")
                ):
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

        >>> plateau = Plateau(3, 3)
        >>> carte = Carte("rouge", "chat")
        >>> plateau.placer_carte(carte, 0, 0)
        True
        >>> plateau.placer_carte(Carte("bleu", "chat"), 0, 1)
        False
        >>> plateau.placer_carte(Carte("vert", "souris"), 0, 1)
        True
        >>> plateau.placer_carte(Carte("jaune", "chat"), 5, 5)
        False
        """
        if not self.verifier_placement(carte, ligne, colonne):
            return False

        self.grille[ligne][colonne] = carte
        return True

    def retire_carte(self, ligne: int, colonne: int) -> Carte | None:
        """Retire une carte du plateau

        Returns:
           Carte ou None: La carte retiree ou None si la case est invalide ou vide

        >>> plateau = Plateau(3, 3)
        >>> carte = Carte("rouge", "chat")
        >>> plateau.placer_carte(carte, 0, 0)
        True
        >>> plateau.retire_carte(0, 0) == carte
        True
        >>> plateau.retire_carte(0, 0) is None
        True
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

        >>> plateau = Plateau(3, 3)
        >>> plateau.compter_cartes()
        0
        >>> plateau.placer_carte(Carte("rouge", "chat"), 0, 0)
        True
        >>> plateau.compter_cartes()
        1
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

        >>> plateau = Plateau(3, 3)
        >>> plateau.nombre_cartes_correct(3)
        False
        >>> plateau.placer_carte(Carte("rouge", "chat"), 0, 0)
        True
        >>> plateau.nombre_cartes_correct(3)
        False
        """
        return self.compter_cartes() == nb_couleurs**2

    def est_complet(self) -> bool:
        """Verifie si toutes les cases du plateau sont occupees

        Returns:
            bool: True si toutes les cases contiennent une carte

         >>> plateau = Plateau(3, 3)
        >>> plateau.est_complet()
        False
        >>> plateau.placer_carte(Carte("rouge", "chat"), 0, 0)
        True
        >>> plateau.est_complet()
        False
        """
        return self.compter_cartes() == (self.nb_lignes * self.nb_colonnes)

    def est_pret(self, nb_couleurs: int) -> bool:
        """Verifie si le plateau est pret pour commencer la partie

        Le plateau doit contenir le nombre exact de cartes et toutes
        les cases doivent etre occupees.

        Returns:
            bool: True si le plateau est pret, False sinon

        >>> plateau = Plateau(3, 3)
        >>> plateau.est_pret(3)
        False
        >>> plateau = Plateau(3, 4)
        >>> plateau.est_pret(3)
        False
        """

        return self.nombre_cartes_correct(nb_couleurs) and self.est_complet()


# ===============================================================================================================================================
# TESTS DOCTEST
# ===============================================================================================================================================

if __name__ == "__main__":
    import doctest

    doctest.testmod()
