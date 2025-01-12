# Model/Deplacement.py

from Model.Consts import CONST
from Model.Couple import *

#
# Codage du déplacement
#
# Pour coder le déplacement, il faut repérer les pions qui se déplacent.
#
# Les déplacements ne doivent pas être modifiés.
# On n'écrira donc pas de setter
# Ils utilisent des couples quand c'est nécessaire
#
# On a besoin de connaître :
# - Le pion qui va se déplacer : Couple (position, bille) --> clé const.SRC
# - La position destination du pion qui va se déplacer : Tuple(ligne, colonne) --> clé const.DST
# - La liste des pions qui vont disparaître : liste de couples (position, bille)
#   Normalement, un seul pion disparaît à chaque déplacement. Mais dans la suite, on permettra aux pions
#   de pouvoir supprimer 2 ou 3 autres pions à la fois, et les pions qui disparaissent pourront "entraîner"
#   d'autres pions dans leur voisinage.
#


def type_deplacement(dep: dict) -> bool:
    """
    Permet de tester si le paramètre peut correspondre ou non à un déplacement.
    Retourne True si le paramètre est un déplacement, False sinon.

    :param dep: Paramètre à tester
    :return: True si c'est un déplacement, False sinon
    """
    if type(dep) is not dict:
        debug(f"Le paramètre {dep} n'est pas un dictionnaire")
        return False
    if CONST.SRC not in dep or CONST.DST not in dep or CONST.RM_LST not in dep:
        debug(f"Le dictionnaire {dep} ne contient pas une des clés {CONST.SRC}, {CONST.DST} ou {CONST.RM_LST}")
        return False
    if not type_couple(dep[CONST.SRC]) or not type_tuple_position(dep[CONST.DST]):
        debug(f"La source {dep[CONST.SRC]} n'est pas un couple ou la destination {dep[CONST.DST]} n'est pas un tuple de position")
        return False
    wrong = "Erreur !"
    if type(dep[CONST.RM_LST]) is not list:
        debug(f"L'élément {dep[CONST.RM_LST]} n'est pas une liste")
        return False
    if next((wrong for p in dep[CONST.RM_LST] if not type_couple(p)), True) == wrong:
        debug(f"Un des éléments de la liste {dep[CONST.RM_LST]} n'est pas un couple")
        return False
    return True


def construireDeplacement(source: tuple[tuple[int, int], str], destination: dict[str,int], billesSuppr: list[tuple[tuple[int, int], str]]) -> dict:
    """
    Fonciton qui construit un dictionnaire représentant un déplacement
    :param source: représente la bille à déplacer
    :param destination: la position finale de la bille à déplacer
    :param billesSuppr: la liste des billes à supprimer après le déplacement
    :raise TypeError : vérifie que le premier paramètre est un couple
    :raise TypeError : vérifie que le second paramètre est une position
    :raise TypeError : vérifie que le troisième paramètre est une liste contenant des couples et est non vide
    :return: un dictionnaire contenant la source, la destination et la liste des billes à supprimer
    """

    if not type_couple(source) :
        raise TypeError("construireDeplacement : le premier paramètre n’est pas un couple")
    if not type_position(destination) :
        raise TypeError("construireDeplacement : le second paramètre n’est pas une position")
    if type(billesSuppr) is not list or not billesSuppr or not all(type_couple(item) for item in billesSuppr) :
       raise TypeError("construireDeplacement : le troisème paramètre n’est pas une liste de couples")

    deplacement = dict()
    deplacement[CONST.SRC] = source
    deplacement[CONST.DST] = positionToTuple(destination)
    deplacement[CONST.RM_LST] = billesSuppr

    return deplacement


def getSourcePositionDeplacement(deplacement: dict) -> dict :
    """
    Fonction qui renvoie la position initiale de la bille
    :param deplacement: deplacement de la bille
    :raise TypeError: vérifie que le paramètre est bien un déplacement
    :return: les coordonnées de la bille à déplacer
    """

    if not type_deplacement(deplacement) :
        raise TypeError("getSourcePositionDeplacement : le paramètre n’est pas un déplacement")
    position = dict()
    position[CONST.NLINE] = deplacement[CONST.SRC][0][0]
    position[CONST.NCOL] = deplacement[CONST.SRC][0][1]

    return position


def getDestinationPositionDeplacement(deplacement: dict) -> dict :
    """
    Fonction qui renvoie la position finale de la bille
    :param deplacement: deplacement de la bille
    :raise TypeError: vérifie que le paramètre est bien un déplacement
    :return: les coordonnées de la destination de la bille
    """

    if not type_deplacement(deplacement) :
        raise TypeError("getDestinationPositionDeplacement : le paramètre n’est pas un déplacement")

    return tupleToPosition(deplacement[CONST.DST])


def getListePositionsASupprimerDeplacement(deplacement: dict) -> dict :
    """
    Fonction qui renvoie la liste des billes à supprimer
    :param deplacement: deplacement de la bille
    :raise TypeError: vérifie que le paramètre est bien un déplacement
    :return: la liste des billes à supprimer
    """
    if not type_deplacement(deplacement) :
        raise TypeError("getDestinationPositionDeplacement : le paramètre n’est pas un déplacement")

    aSuppr =  deplacement[CONST.RM_LST]
    aRetirer = []
    for i in aSuppr :
        tuple, value = i
        aRetirer.append(tupleToPosition(tuple))
    return aRetirer