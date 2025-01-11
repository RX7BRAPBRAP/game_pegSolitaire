# Model/Coordonnees.py
from Model.Consts import CONST

from Model.debug import *


#
# Les positions ne sont pas toujours faciles à gérer !
#
# Sur une image, quand on parle d'un pixel (x, y), x représente la colonne et y la ligne.
# Dans un tableau, quand on cherche la valeur tab[i][j], cette fois, c'est i qui désigne la ligne et j la colonne.
#
# Pour tenter d'éviter d'intervertir ligne/colonne, on va créer un dictionnaire avec deux clés bien explicites
# - la clé CONST.NLINE qui représentera le numéro de ligne
# - la clé CONST.NCOL qui représentera le numéro de colonne
#


def type_position(position: dict) -> bool:
    """
    Fonction permettant de déterminer si le paramètre peut représenter ou non une position.

    Cette fonction ne peut valider la valeur des lignes/colonnes si ce n'est le fait qu'elle doit être positive

    :param position: Position à tester
    :return: True si le paramètre correspond à une position, False sinon
    """
    if type(position) is not dict:
        debug(f"Le paramètre {position} n'est pas un dictionnaire")
        return False
    if CONST.NLINE not in position or CONST.NCOL not in position:
        debug(f"Le dictionnaire {position} ne contient pas une des clés {CONST.NLINE} ou {CONST.NCOL}")
        return False
    if type(position[CONST.NLINE]) is not int or type(position[CONST.NCOL]) is not int:
        debug(f"Une des valeurs du dictionnaire {position} n'est pas un entier")
        return False
    return True


def type_tuple_position(pos: tuple[int, int]) -> bool:
    """
    Permet de déterminer si le paramètre peut être considéré comme un tuple de position.

    :param pos: Paramètre à tester
    :return: True s'il correspond à un tuple de deux entiers, False sinon
    """
    if type(pos) is not tuple:
        debug(f"Le paramètre {pos} n'est pas un tuple")
        return False
    if len(pos) != 2:
        debug(f"Le tuple {pos} ne contient pas deux éléments")
        return False
    if type(pos[0]) is not int or type(pos[1]) is not int:
        debug(f"Un des éléments du tuple {pos} n'est pas un entier")
        return False
    return True


def construirePosition(nline : int, ncol : int) -> dict[str,int]:
    """
    Fonction permettant de construire la position
    :param nline: désigne la ligne (x) de la position
    :param ncol: désigne la colonne (y) de la position
    :raise TypeError: vérifie que les paramètres sont de type int
    :return: Dictionnaire représentant la position

    """

    if type(nline) is not int or type(ncol) is not int:
        raise TypeError("Un des paramètres n'est pas de type int")

    position = dict()
    position [CONST.NLINE] = nline
    position [CONST.NCOL] = ncol

    return position

def getLignePosition(position: dict) -> int :
    """
    Fonction permettant de retourner la ligne de la position
    :param position: position dont on veut connaitre la ligne
    :raise TypeError: vérifie que le paramètre est un dictionnaire
    :return: le numéro de ligne
    """
    if type_position(position) is False:
        raise TypeError("getLignePosition : Le paramètre n’est pas une position")

    nligne = position[CONST.NLINE]

    return nligne

def getColonnePosition(position: dict) -> int :
    """
    Fonction permettant de retourner la colonne de la position
    :param position: position dont on veut connaitre la colonne
    :raise TypeError: vérifie que le paramètre est un dictionnaire
    :return: le numéro de colonne
    """
    if type_position(position) is False:
        raise TypeError("getColonnePosition : Le paramètre n’est pas une position ")

    ncol = position[CONST.NCOL]

    return ncol


def positionToTuple(position: dict[str, int]) -> tuple[int,int] :
    """
    Fonction qui transforme une position en tuple
    :param position: position que l'on veut transformer en tuple
    :raise TypeError: vérifie que le paramètre est une position
    :return: un tuple de position

    """

    if not type_position(position) :
        raise TypeError("positionToTuple : Le paramètre n’est pas une position")

    return position[CONST.NLINE], position[CONST.NCOL]


def tupleToPosition(pos: tuple[int,int]) -> dict[str, int]:
    """
    Fonction qui transforme un tuple en position
    :param pos: tuple que l'on veut transformer en position
    :raise TypeError: vérifie que le paramètre est un tuple
    :return: un dictionnaire de position
    """
    if not type_tuple_position(pos) :
        raise TypeError("tupleToPosition : Le paramètre ne correspond pas à une position")

    return construirePosition(pos[0], pos[1])


