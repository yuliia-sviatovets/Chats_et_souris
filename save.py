import json
from dataclasses import dataclass
from pathlib import Path

from model import Carte, Contenu, Couleur, Jeton, Plateau

GAME_SAVE = Path("sauvegarde.json")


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


def sauvegarder_partie(etat: EtatSauvegarder) -> None:
    """Enregistre la partie dans un fichier JSON"""

    grille: list[list[dict | None]] = []

    for ligne in etat.plateau.grille:
        ligne_json: list[dict | None] = []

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

    donnees = {
        "taille": etat.taille,
        "vies": etat.vies,
        "scores": etat.scores,
        "couleurs": [couleur.value for couleur in etat.couleurs],
        "phase": etat.phase,
        "couleur_choisie": etat.couleur_choisie.value,
        "animal_choisi": etat.animal_choisi.value,
        "jeton_choisi": etat.jeton_choisi.value,
        "plateau": grille,
    }

    with GAME_SAVE.open("w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, indent=4, ensure_ascii=False)


def charger_partie() -> EtatSauvegarder | None:
    """Charge une partie depuis le fichier JSON"""
    if not GAME_SAVE.exists():
        return

    with GAME_SAVE.open("r", encoding="utf-8") as fichier:
        donnees: dict = json.load(fichier)

    taille: int = donnees["taille"]
    plateau = Plateau(taille, taille)

    for i, ligne in enumerate(donnees["plateau"]):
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
        couleurs=[Couleur(c) for c in donnees["couleurs"]],
        phase=donnees["phase"],
        couleur_choisie=Couleur(donnees["couleur_choisie"]),
        animal_choisi=Contenu(donnees["animal_choisi"]),
        jeton_choisi=Jeton(donnees["jeton_choisi"]),
    )


def retirer_partie() -> None:
    GAME_SAVE.unlink(True)
