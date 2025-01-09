from random import random, shuffle

from Model.Deplacement import *
from Model.Position import *
from Model.debug import debug


#
# Le plateau représente la grille où sont placées les billes (pegs).
# Il constitue le coeur du jeu car c'est dans ce fichier
# où vont être programmées toutes les règles du jeu.
#
# Un plateau sera simplement une liste de liste.
#
# Pour simplifier l'implémentation, on imposera que toutes les lignes possèdent
# le même nombre de cases (tableau 2D régulier).
#
# Les cases du plateau ne pourront contenir que None pour indiquer une case qui n'existe pas
# ou une "bille".
#
# Un emplacement vide est une bille contenant la propriété const.EMPTY ! (Se rappeler que None ne
# désigne pas une case vide mais une "case inexistante").
#

def type_plateau(plateau: list[list[dict[str, str] | None]]) -> bool:
    """
    Permet de vérifier que le paramètre correspond à un plateau.
    Renvoie True si c'est le cas, False sinon.

    :param plateau: Objet qu'on veut tester
    :return: True s'il correspond à un plateau, False sinon
    """
    if type(plateau) is not list:
        return False
    wrong = "Erreur !"
    if len(plateau) == 0:
        return False
    if type(plateau[0]) is not list:
        return False
    n_c = len(plateau[0])
    if next((wrong for line in plateau if type(line) is not list or len(line) != n_c), True) == wrong:
        return False
    if next((wrong for line in plateau for c in line if c is not None and not type_bille(c)), True) == wrong:
        return False
    return True


def construirePlateauAnglais() -> list:
    """
Fonction créant le plateau type Anglais
    :return: le plateau type Anglais
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.PEG
    ligne = []

    for i in range(7):
        col = []
        for j in range(7):
            if (i < 2 and j < 2) or (i < 2 and j > 4) or (i > 4 and j < 2) or (i > 4 and j > 4):
                col.append(None)
            elif i == 3 and j == 3 :
                billeVide= dict()
                billeVide[CONST.PROPERTY] = CONST.EMPTY
                col.append(billeVide)
            else :
                col.append(bille)
        ligne.append(col)

    return ligne


def construirePlateauAllemand() -> list:
    """
    Fonction créant le plateau type Allemand
    :return: le plateau type Allemand
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.PEG
    ligne = []

    for i in range(9):
        col = []
        for j in range(9):
            if (i < 3 and j < 3) or (i < 3 and j > 5) or (i > 5 and j < 3) or (i > 5 and j > 5):
                col.append(None)
            elif i == 4 and j == 4 :
                billeVide= dict()
                billeVide[CONST.PROPERTY] = CONST.EMPTY
                col.append(billeVide)
            else :
                col.append(bille)
        ligne.append(col)

    return ligne


def construirePlateauAsymetrique() -> list:
    """
    Fonction créant le plateau type Asymétrique
    :return: le plateau type Asymetrique
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.PEG
    ligne = []

    for i in range(8):
        col = []
        for j in range(8):
            if (i < 2 and j < 3) or (i < 2 and j > 4) or (i > 5 and j < 2) or (i > 5 and j > 4):
                col.append(None)
            elif i == 4 and j == 5 :
                billeVide= dict()
                billeVide[CONST.PROPERTY] = CONST.EMPTY
                col.append(billeVide)
            else :
                col.append(bille)
        ligne.append(col)

    return ligne


def construirePlateauDiamant() -> list:
    """
    Fonction créant le plateau type Diamant
    :return: le plateau type Diamant
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.PEG
    ligne = []

    for i in range(9):
        col = []
        for j in range(9):
            if (9//2-i) + (9//2+j) <= 9//2 :
                col.append(bille)
            elif i == 5 and j == 5 :
                billeVide= dict()
                billeVide[CONST.PROPERTY] = CONST.EMPTY
                col.append(billeVide)
            else :
                col.append(None)
        ligne.append(col)

    return ligne


def construirePlateauEurope() -> list:
    """
    Fonction créant le plateau type Europe
    :return: le plateau type Europe
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.PEG
    ligne = []

    for i in range(7):
        col = []
        for j in range(7):
            if (i == 0 and (j < 2 or j > 4)) or (i == 1  and (j == 1 or j == 6)) or (i == 5  and (j == 0 or j == 6)) or (i == 6 and (j < 2 or j > 4)) or (i == 6 and j > 4):
                col.append(None)
            elif i == 2 and j == 3 :
                billeVide= dict()
                billeVide[CONST.PROPERTY] = CONST.EMPTY
                col.append(billeVide)
            else :
                col.append(bille)
        ligne.append(col)

    return ligne

def getDimensionsPlateau(plateau: list) -> tuple[int, int] :
    """
    Fonction qui retourne la dimension du plateau
    :param plateau: plateau dont on veut connaitre les dimensions
    :return: nombre de lignes et de colonnes du plateau
    """

    if type_plateau(plateau) is False :
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau")

    return len(plateau),len(plateau[0])


def verifierPositionPlateau(plateau: list, position: dict)-> bool:
    """
    Fonction qui verifie la position du plateau
    :param plateau: plateau sur lequel on veut verifier la position d'une bille
    :param position:
    :return: True si la position existe, False sinon
    """
    if not type_plateau(plateau) :
        raise TypeError("verifierPositionPlateau : le premier paramètre n’est pas un plateau ")

    if not type_position(position) :
        raise TypeError("verifierPositionPlateau : le second paramètre n’est pas une position")

    nbligne, nbcolonne = getDimensionsPlateau(plateau)
    return position[CONST.NLINE] >= 0 and position[CONST.NLINE] < nbligne and position[CONST.NCOL] >= 0 and position[CONST.NCOL] < nbcolonne and plateau[position[CONST.NLINE]][position[CONST.NCOL]] != None


def getPropertyPlateau(plateau: list, position: dict) -> str :
    """
    Fonction qui retourne la propriete de la position sur le plateau
    :param plateau:
    :param position:
    :return:
    """

    if not verifierPositionPlateau(plateau, position) :
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY]