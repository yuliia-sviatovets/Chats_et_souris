import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from model import Carte, Contenu, Couleur, Jeton, Plateau

# ============================================================
# CONSTANTES
# ============================================================

GAME_SAVE = Path("sauvegarde.json")
VERSION_HISTORIQUE = 1

# ============================================================
# STRUCTURE DES DONNEES
# ============================================================


@dataclass
class EtatSauvegarder:
    """Contient toutes les informations d'une partie sauvegardee"""

    plateau: Plateau
    taille: int
    vies: int
    scores: list[int]
    couleurs: list[Couleur]
    phase: str
    couleur_choisie: Couleur
    animal_choisi: Contenu
    jeton_choisi: Jeton


# ============================================================
# CONVERSION DES DONNEES
# ============================================================


def etat_vers_dict(etat: EtatSauvegarder) -> dict:
    """Convertit l'etat d'une partie en dictionnaire

    >>> plateau = Plateau(3, 3)
    >>> plateau.grille[0][0] = Carte(Couleur.RED, Contenu.CHAT)
    >>> etat = EtatSauvegarder(
    ...     plateau, 3, 2, [1, 2],
    ...     [Couleur.RED, Couleur.BLUE, Couleur.GREEN],
    ...     "jeu", Couleur.RED, Contenu.CHAT, Jeton.GREEN
    ... )
    >>> donnees = etat_vers_dict(etat)
    >>> donnees["taille"], donnees["vies"], donnees["scores"]
    (3, 2, [1, 2])
    >>> donnees["plateau"][0][0]["contenu"]
    'chat'
    >>> donnees["plateau"][0][1] is None
    True
    """

    grille = []

    for ligne in etat.plateau.grille:
        ligne_json = []

        for carte in ligne:
            if carte is None:
                ligne_json.append(None)
            else:
                ligne_json.append(
                    {
                        "couleur": carte.couleur.value,
                        "contenu": carte.contenu.value,
                        "retournee": carte.retournee,
                        "jetons": [jeton.value for jeton in carte.jetons],
                    }
                )

        grille.append(ligne_json)

    return {
        "plateau": grille,
        "taille": etat.taille,
        "vies": etat.vies,
        "scores": etat.scores,
        "couleurs": [couleur.value for couleur in etat.couleurs],
        "phase": etat.phase,
        "couleur_choisie": etat.couleur_choisie.value,
        "animal_choisi": etat.animal_choisi.value,
        "jeton_choisi": etat.jeton_choisi.value,
    }


def dicte_vers_etat(donnees: dict) -> EtatSauvegarder:
    """Reconstruit l'etat d'une partie depuis un dictionnaire
    >>> donnees = {
    ...     "plateau": [[{"couleur": "red", "contenu": "chat",
    ...     "retournee": True, "jetons": ["green"]}, None, None],
    ...     [None, None, None], [None, None, None]],
    ...     "taille": 3, "vies": 2, "scores": [1, 2],
    ...     "couleurs": ["red", "blue", "green"],
    ...     "phase": "jeu", "couleur_choisie": "red",
    ...     "animal_choisi": "chat", "jeton_choisi": "green"
    ... }
    >>> etat = dicte_vers_etat(donnees)
    >>> etat.taille, etat.vies, etat.scores
    (3, 2, [1, 2])
    >>> carte = etat.plateau.grille[0][0]
    >>> carte.contenu == Contenu.CHAT and carte.retournee
    True
    >>> carte.jetons == {Jeton.GREEN}
    True
    """

    taille = donnees["taille"]
    plateau = Plateau(taille, taille)

    grille_json = donnees["plateau"]

    # Corrige les anciennes sauvegardes mal formatees
    if len(grille_json) == taille**2:
        grille_json = [grille_json[(i + 1) * taille - 1] for i in range(taille)]

    for i, ligne in enumerate(grille_json):
        for j, carte_json in enumerate(ligne):
            if carte_json is not None:
                carte = Carte(
                    Couleur(carte_json["couleur"]), Contenu(carte_json["contenu"])
                )

                carte.retournee = carte_json["retournee"]
                carte.jetons = {Jeton(jeton) for jeton in carte_json["jetons"]}

                plateau.grille[i][j] = carte

    return EtatSauvegarder(
        plateau=plateau,
        taille=taille,
        vies=donnees["vies"],
        scores=donnees["scores"],
        couleurs=[Couleur(couleur) for couleur in donnees["couleurs"]],
        phase=donnees["phase"],
        couleur_choisie=Couleur(donnees["couleur_choisie"]),
        animal_choisi=Contenu(donnees["animal_choisi"]),
        jeton_choisi=Jeton(donnees["jeton_choisi"]),
    )


# ============================================================
# GESTION DU FICHIER JSON
# ============================================================


def ecrire_historique(historique: dict) -> None:
    """Enregistre l'historique dans le fichier JSON"""

    fichier_temporaire = GAME_SAVE.with_suffix(".tmp")

    with fichier_temporaire.open("w", encoding="utf-8") as fichier:
        json.dump(historique, fichier, indent=4, ensure_ascii=False)

    fichier_temporaire.replace(GAME_SAVE)


def charger_historique() -> dict:
    """Charge l'historique ou convertit une ancienne sauvegarde"""
    if not GAME_SAVE.exists():
        return {"version": VERSION_HISTORIQUE, "sauvegardes": []}

    with GAME_SAVE.open("r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)

    # Verifie si le fichier utilise deja le nouveau format
    if "sauvegardes" in donnees:
        return donnees

    # Convertit une ancienne sauvegarde au nouveau format
    identifiant = str(uuid4())

    date = datetime.fromtimestamp(GAME_SAVE.stat().st_mtime).isoformat(
        timespec="seconds"
    )

    historique = {
        "version": VERSION_HISTORIQUE,
        "sauvegardes": [
            {
                "id": identifiant,
                "date": date,
                "etat": donnees,
            }
        ],
    }

    # Enregistre la conversion pour conserver le meme identifiant
    ecrire_historique(historique)

    return historique


# ============================================================
# SAUVEGARDE D'UNE PARTIE
# ============================================================
def sauvegarder_partie(etat: EtatSauvegarder) -> str:
    """Ajoute une nouvelle partie a l'historique"""

    historique = charger_historique()
    identifiant: str = str(uuid4())

    nouvelle_sauvegarde = {
        "id": identifiant,
        "date": datetime.now().isoformat(timespec="seconds"),
        "etat": etat_vers_dict(etat),
    }

    historique["sauvegardes"].append(nouvelle_sauvegarde)

    ecrire_historique(historique)

    return identifiant


# ============================================================
# CONSULTATION DE L'HISTORIQUE
# ============================================================


def lister_sauvegardes() -> list[dict]:
    """Retourne toutes les sauvegardes de la plus recente a la plus ancienne"""

    historique = charger_historique()

    sauvegardes = historique["sauvegardes"]

    return sorted(sauvegardes, key=lambda sauvegarde: sauvegarde["date"], reverse=True)


# ============================================================
# CHARGEMENT D'UNE PARTIE
# ============================================================


def charger_partie(identifiant: str | None = None) -> EtatSauvegarder | None:
    """Charge une partie selectionnee dans l'historique"""

    sauvegardes = lister_sauvegardes()

    if not sauvegardes:
        return None

    # Sans identifiant, charge la sauvegarde la plus recente
    if identifiant is None:
        sauvegarde = sauvegardes[0]
    else:
        sauvegarde = None

        for element in sauvegardes:
            if element["id"] == identifiant:
                sauvegarde = element
                break

    if sauvegarde is None:
        return None

    return dicte_vers_etat(sauvegarde["etat"])


# ============================================================
# SUPPRESSION D'UNE SAUVEGARDE
# ============================================================


def supprimer_sauvegarde(identifiant: str) -> bool:
    """Supprime une seule sauvegarde de l'historique"""

    historique = charger_historique()

    sauvegardes = historique["sauvegardes"]

    nombre_initial = len(sauvegardes)

    historique["sauvegardes"] = [
        sauvegarde for sauvegarde in sauvegardes if sauvegarde["id"] != identifiant
    ]

    if len(historique["sauvegardes"]) == nombre_initial:
        return False

    ecrire_historique(historique)

    return True
