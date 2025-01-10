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

    elif configPlateau == CONST.GERMAN :
        jeu[CONST.BOARD] = construirePlateauAllemand()

    elif configPlateau == CONST.EUROPE :
        jeu[CONST.BOARD] = construirePlateauEurope()

    elif configPlateau == CONST.DIAMOND :
        jeu[CONST.BOARD] = construirePlateauDiamant()

    elif configPlateau == CONST.ASYMMETRIC :
        jeu[CONST.BOARD] = construirePlateauAsymetrique()
        jeu[CONST.SYMMETRIES] = CONST.NONE

    i = 0
    res = False
    while i < len(jeu[CONST.BOARD]) and res == False :
        j = 0
        while j < len(jeu[CONST.BOARD]) and res == False :
            if getPropertyPlateau(jeu[CONST.BOARD],construirePosition(i,j))  == construireVide() :
                jeu[CONST.CENTER] = construirePosition(i,j)
                res = True
            j += 1
        i += 1

    return jeu