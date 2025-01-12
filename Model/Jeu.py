# Model/Jeu.py

from Model.Consts import CONST
from Model.Plateau import *
from Model.Position import *

#
# Stockage du jeu consistant en :
# - Un plateau stocké dans la clé const.BOARD
# - Une position désignant la bille à retirer dans la clé const.CENTER
# - Les éventuels axes de symétrie dans la clé const.SYMMETRIES
#


def type_jeu(jeu: dict) -> bool:
    """
    Détermine si le paramètre peut être un jeu ou non

    :param jeu: paramètre à tester
    :return: True si le paramètre est un jeu, False sinon
    """
    if type(jeu) is not dict:
        return False
    if len(jeu) < 4  or CONST.BOARD not in jeu or CONST.CENTER not in jeu or CONST.SYMMETRIES not in jeu\
            or CONST.NAME not in jeu:
        return False
    if jeu[CONST.NAME] not in CONST.CONFIGURATIONS:
        return False
    if not type_plateau(jeu[CONST.BOARD]):
        return False
    if not type_position(jeu[CONST.CENTER]):
        return False
    if jeu[CONST.SYMMETRIES] not in CONST.SYMMETRY_VALUES:
        return False
    return True


def construireJeu(configPlateau: dict) -> dict :
    """
    Fcontion permettant de construire un jeu
    :param configPlateau: configuration du plateau souhaité
    :raise TypeError: vérifie que le paramètre est de type str
    :raise ValueError: vérifie que le paramètre est un jeu
    :return: dictionnaire de jeu
    """
    if type(configPlateau) is not str:
        raise TypeError("construireJeu : le paramètre n’est pas une chaîne de caractères")
    if configPlateau not in CONST.CONFIGURATIONS:
        raise ValueError (f"construireJeu : La configuration {configPlateau} n’est pas reconnue")

    jeu = dict()
    jeu[CONST.NAME] = configPlateau
    jeu[CONST.SYMMETRIES] = CONST.ALL

    if configPlateau == CONST.ENGLISH :
        jeu[CONST.BOARD] = construirePlateauAnglais()
        jeu[CONST.CENTER] = {CONST.NLINE: 3, CONST.NCOL: 3}

    elif configPlateau == CONST.GERMAN :
        jeu[CONST.BOARD] = construirePlateauAllemand()
        jeu[CONST.CENTER] = {CONST.NLINE: 4, CONST.NCOL: 4}

    elif configPlateau == CONST.EUROPE :
        jeu[CONST.BOARD] = construirePlateauEurope()
        jeu[CONST.CENTER] = {CONST.NLINE: 2, CONST.NCOL: 3}

    elif configPlateau == CONST.DIAMOND :
        jeu[CONST.BOARD] = construirePlateauDiamant()
        jeu[CONST.CENTER] = {CONST.NLINE: 4, CONST.NCOL: 4}

    elif configPlateau == CONST.ASYMMETRIC :
        jeu[CONST.BOARD] = construirePlateauAsymetrique()
        jeu[CONST.SYMMETRIES] = CONST.NONE
        jeu[CONST.CENTER] = {CONST.NLINE: 4, CONST.NCOL: 3}

    return jeu


def getNomJeu(jeu: dict) -> str :
    """
    Fonction permettant de récupérer le Nom du jeu
    :param jeu: jeu dont on veut connaitre le nom
    :raise TypeError: vérifie que le paramètre est de type jeu
    :return: le nom du jeu
    """
    if not type_jeu(jeu) :
        raise TypeError("getNomJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.NAME]

def getCentreJeu(jeu: dict) -> dict :
    """
    Fonction permettant de récupérer la position du centre du jeu
    :param jeu: jeu dont on veut connaitre la position du centre du jeu
    :raise TypeError: vérifie que le paramètre est de type jeu
    :return: la position du centre du jeu
    """
    if not type_jeu(jeu) :
        raise TypeError("getCentreJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.CENTER]

def getPlateauJeu(jeu: dict) -> dict :
    """
    Fonction permettant de récupérer le plateau du jeu
    :param jeu: jeu dont on veut connaitre la disposition du plateau
    :raise TypeError: vérifie que le paramètre est de type jeu
    :return: le plateau du jeu
    """
    if not type_jeu(jeu) :
        raise TypeError("getPlateauJeu : Le paramètre ne représente pas un jeu")
    return jeu[CONST.BOARD]

def getSymetriesJeu(jeu: dict) -> str :
    """
    Fonction permettant de savoir si le plateau est symétrique
    :param jeu: jeu dont on veut connaitre la symétrie
    :raise TypeError: vérifie que le paramètre est de type jeu
    :return: la symétrie du plateau
    """
    if not type_jeu(jeu) :
        raise TypeError("getSymetriesJeu : Le paramètre ne représente pas un jeu")

    return jeu[CONST.SYMMETRIES]


def getScoreJeu(jeu: dict) -> int:

    if not type_jeu(jeu) :
        raise TypeError("getScoreJeu : le paramètre n’est pas un jeu")

    return getScorePlateau(jeu[CONST.BOARD], jeu[CONST.CENTER])