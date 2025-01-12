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
    ligne = []
    taillePlateau = 7

    for i in range(taillePlateau):
        col = []
        for j in range(taillePlateau):
            if (i < 2 and j < 2) or (i < 2 and j > 4) or (i > 4 and j < 2) or (i > 4 and j > 4):
                col.append(None)
            elif i == 3 and j == 3:
                col.append(construireVide())
            else:
                col.append(construireBille(CONST.THREE))
        ligne.append(col)

    return ligne


def construirePlateauAllemand() -> list:
    """
    Fonction créant le plateau type Allemand
    :return: le plateau type Allemand
    """
    ligne = []
    taillePlateau = 9

    for i in range(taillePlateau):
        col = []
        for j in range(taillePlateau):
            if (i < 3 and j < 3) or (i < 3 and j > 5) or (i > 5 and j < 3) or (i > 5 and j > 5):
                col.append(None)
            elif i == 4 and j == 4:
                col.append(construireVide())
            else:
                col.append(construireBille())
        ligne.append(col)

    return ligne


def construirePlateauAsymetrique() -> list:
    """
    Fonction créant le plateau type Asymétrique
    :return: le plateau type Asymetrique
    """
    ligne = []
    taillePlateau = 8

    for i in range(taillePlateau):
        col = []
        for j in range(taillePlateau):
            if (i < 3 and j < 2) or (i < 3 and j > 4) or (i > 5 and j < 2) or (i > 5 and j > 4):
                col.append(None)
            elif i == 4 and j == 3:
                col.append(construireVide())
            else:
                col.append(construireBille())
        ligne.append(col)

    return ligne


def construirePlateauDiamant() -> list:
    """
    Fonction créant le plateau type Diamant
    :return: le plateau type Diamant
    """
    plateau = []
    taillePlateau = 9
    centre = taillePlateau // 2

    for i in range(taillePlateau):
        ligne = []
        for j in range(taillePlateau):

            if i == 4 and j == 4:
                ligne.append(construireVide())
            elif abs(centre - i) + abs(centre - j) <= centre:
                ligne.append(construireBille())
            else:
                ligne.append(None)

        plateau.append(ligne)

    return plateau


def construirePlateauEurope() -> list:
    """
    Fonction créant le plateau type Europe
    :return: le plateau type Europe
    """
    plateau = []
    taillePlateau = 7

    for i in range(taillePlateau):
        ligne = []
        for j in range(taillePlateau):
            if (i == 0 and (j < 2 or j > 4)) or (i == 1 and (j == 0 or j == 6)) or (i == 5 and (j == 0 or j == 6)) or (
                    i == 6 and (j < 2 or j > 4)) or (i == 6 and j > 4):
                ligne.append(None)
            elif i == 2 and j == 3:
                ligne.append(construireVide())
            else:
                ligne.append(construireBille())
        plateau.append(ligne)

    return plateau


def getDimensionsPlateau(plateau: list) -> tuple[int, int]:
    """
    Fonction qui retourne la dimension du plateau
    :param plateau: plateau dont on veut connaitre les dimensions
    :return: nombre de lignes et de colonnes du plateau
    """
    if not type_plateau(plateau):
        raise TypeError("getDimensionsPlateau : le paramètre n’est pas un plateau")

    nbLignes = len(plateau)
    nbColonnes = len(plateau[0])

    return nbLignes, nbColonnes


def verifierPositionPlateau(plateau: list, position: dict) -> bool:
    """
    Fonction qui verifie la position du plateau
    :param plateau: plateau sur lequel on veut verifier la position d'une bille
    :param position: position à vérifier sur le plateau
    :return: True si la position existe, False sinon
    """
    if not type_plateau(plateau):
        raise TypeError("verifierPositionPlateau : le premier paramètre n’est pas un plateau ")

    if not type_position(position):
        raise TypeError("verifierPositionPlateau : le second paramètre n’est pas une position")

    nbligne, nbcolonne = getDimensionsPlateau(plateau)
    return position[CONST.NLINE] >= 0 and position[CONST.NLINE] < nbligne and position[CONST.NCOL] >= 0 and position[
        CONST.NCOL] < nbcolonne and (plateau[position[CONST.NLINE]][position[CONST.NCOL]] != None)


def getPropertyPlateau(plateau: list, position: dict) -> str:
    """
    Fonction qui retourne la propriete de la position sur le plateau
    :param plateau: plateau sur lequel on veut verifier la propriété d'une bille
    :param position: position pour laquelle on veut connaitre la proprété de la bille
    :raise ValueError: vérifie que la position
    :return: la propriété de la position sur le plateau
    """

    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getPropertyPlateau : La position est en dehors du plateau")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY]


def afficherPlateau(plateau: list) -> None:
    """
    Fonction permettant d'afficher visuellement les plateaux
    :param plateau: plateau à afficher
    :return: None
    """
    listeLettres = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']

    for i in range(len(plateau)):
        print(listeLettres[i], end=' ')
        for j in range(len(plateau[0])):
            if plateau[i][j] != None:
                if plateau[i][j][CONST.PROPERTY] == CONST.EMPTY:
                    print('.', end=' ')
                else:
                    print('O', end=' ')
            else:
                print(' ', end=' ')
        print()
    print(' ', end=' ')
    for n in range(0, len(plateau)):
        print(n + 1, end=' ')

    return None


def getBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> dict[str, str]:
    """
    Fonction qui récupère la bille situé à une position donnée sur le plateau
    :param plateau: terrain de jeu
    :param position: dictionnaire contenant les coordonnées de la case ciblée
    :raise ValueError: vérifie que la position existe
    :raise ValueError: vérifie que la position contient une bille
    :return: la bille située à la position donnée
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getBillePlateau : La position est en dehors du plateau")

    if plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY] == CONST.EMPTY:
        raise ValueError("getBillePlateau : Il n’y pas de bille en position donnée")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]]


# pour tests fonctions
# plateau = construirePlateauEurope()
# afficherPlateau(plateau)
# position = {CONST.NLINE: 0, CONST.NCOL: 2}
# print("\n")
# print(getBillePlateau(plateau, position))


def setBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int], bille: dict[str, str]) -> dict[str, str]:
    """
    Fonction place ou met à jour une bille à une postion donnée sur le plateau
    :param plateau: terrain de jeu
    :param position: dictionnaire contenant les coordonnées de la case ciblée
    :param bille: la valeur à appliquer
    :return: la position avant le changement
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("getBillePlateau : La position est en dehors du plateau")

    billeRemplace = plateau[position[CONST.NLINE]][position[CONST.NCOL]].copy()
    plateau[position[CONST.NLINE]][position[CONST.NCOL]][CONST.PROPERTY] = bille[CONST.PROPERTY]

    return billeRemplace


# test
# print(setBillePlateau(plateau, position, construireVide()))
# afficherPlateau(plateau)
# print("\n")


def isBillePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> bool:
    """
    Fonction vérifie s'il y a une bille présente à la position donnée sur le plateau
    :param plateau: terrain de jeu
    :param position: dictionnaire contenant les coordonnées de la case ciblée
    :raise TypeError: vérifie que le premier paramètre est un plateau
    :raise TypeError: vérifie que le second paramètre est une position
    :return: True si la case contient une bille, False sinon
    """
    if not type_plateau(plateau):
        raise TypeError("isBillePlateau : Le premier paramètre n'est pas un plateau")

    if not type_position(position):
        raise TypeError("isBillePlateau : Le deuxième paramètre n'est pas une position")

    return not plateau[position[CONST.NLINE]][position[CONST.NCOL]] == construireVide()


# test
# print(isBillePlateau(plateau, position))
# afficherPlateau(plateau)

def isPositionVidePlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> bool:
    """
    Fonction vérifie s'il y a une "bille vide" présente à la position donnée sur le plateau
    :param plateau: terrain de jeu
    :param position: dictionnaire contenant les coordonnées de la case ciblée
    :raise ValueError: vérifie que la position existe
    :return: True si la case contient une "bille vide", False sinon
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("isPositionVidePlateau : La position est en dehors du plateau")

    return plateau[position[CONST.NLINE]][position[CONST.NCOL]] == construireVide()


# test
# print(isPositionVidePlateau(plateau, position))
# afficherPlateau(plateau)

def viderPositionPlateau(plateau: list[list[dict[str, str] | None]], position: dict[str, int]) -> None:
    """
    Fonction qui vide la position spécifiée
    :param plateau: terrain de jeu
    :param position: dictionnaire contenant les coordonnées de la case ciblée
    :raise ValueError: vérifie que la position existe
    :return: rien
    """
    if not verifierPositionPlateau(plateau, position):
        raise ValueError("viderPositionPlateau : La position est en dehors du plateau")

    plateau[position[CONST.NLINE]][position[CONST.NCOL]] = construireVide()

    return None


def checkListe(liste: list) -> bool :
    """
    Fonction qui vérifie si la liste des éléments à retirer contient au moins 2 billes
    :param liste: liste des éléments à supprimer
    :return: True si la liste contient au moins 2 bille sinon False
    """
    cpt = 0
    for i in range(len(liste)):
        tuple, contenu = liste[i]
        if contenu != CONST.EMPTY :
            cpt+=1
    return cpt >= 2

def construireDeplacement_sub(plateau: list[list[dict[str, str] | None]], source: dict[str, int],destination: dict[str, int]) -> dict | None:
    """
    Fonction créant la liste des billes à supprimer et le déplacement en fonction de la validité du deplacement
    :param plateau: terrain de jeu
    :param source: position de départ
    :param destination: position d'arrivée
    :return: le deplacement à effectué sinon rien
    """
    liste = []
    if source[CONST.NLINE] == destination[CONST.NLINE]:
        for i in range(source[CONST.NCOL], destination[CONST.NCOL],
                       1 if source[CONST.NCOL] < destination[CONST.NCOL] else -1):
            prop = getPropertyPlateau(plateau, construirePosition(source[CONST.NLINE], i))
            if prop == CONST.EMPTY:
                liste.append(construireCouple(construirePosition(source[CONST.NLINE], i), construireVide()))
            else:
                liste.append(construireCouple(construirePosition(source[CONST.NLINE], i), getBillePlateau(plateau, construirePosition(source[CONST.NLINE], i))))

    else:
        for i in range(source[CONST.NLINE], destination[CONST.NLINE],
                       1 if source[CONST.NLINE] < destination[CONST.NLINE] else -1):
            prop = getPropertyPlateau(plateau, construirePosition(i, source[CONST.NCOL]))
            if prop == CONST.EMPTY:
                liste.append(construireCouple(construirePosition(i, source[CONST.NCOL]), construireVide()))
            else:
                liste.append(construireCouple(construirePosition(i, source[CONST.NCOL]), getBillePlateau(plateau, construirePosition(i, source[CONST.NCOL]))))

    if (checkListe(liste)):
        return construireDeplacement(
        (positionToTuple(source), plateau[source[CONST.NLINE]][source[CONST.NCOL]][CONST.PROPERTY]), destination, liste)
    return None

def getMaxDeplacementPlateau(plateau: list[list[dict[str, str] | None]], source: dict[str, int]) -> int:
    """
    Sous Fonction qui détermine le nombre de case à sauter possible en fonction du type de la bille
    :param plateau: terrain de jeu
    :param source: bille à déplacer
    :return: nombre de cases à sauter possibles
    """
    if getBillePlateau(plateau, source)[CONST.PROPERTY] == CONST.PEG:
        return 2
    elif getBillePlateau(plateau, source)[CONST.PROPERTY] == CONST.TWO:
        return 3
    elif getBillePlateau(plateau, source)[CONST.PROPERTY] == CONST.THREE:
        return 4
    raise ValueError("Valeur de bille inconnue")

def getDeplacementPlateau(plateau: list[list[dict[str, str] | None]], source: dict[str, int], destination: dict[str, int]) -> list | None:
    """
    Fcontion générant un déplacement valide d'une bille
    :param plateau: terrain de jeu
    :param source: position de départ de la bille
    :param destination: position d'arrivée de la bille
    :raise TypeError: vérifie que la source est une position valide
    :raise TypeError: vérifie que la destination est une position valide
    :return: retourne le deplacement si valide sinon rien
    """
    if not verifierPositionPlateau(plateau, source):
        raise ValueError("getDeplacementPlateau : la source est en dehors du plateau")
    if not verifierPositionPlateau(plateau, destination):
        raise ValueError("getDeplacementPlateau : la destination est en dehors du plateau")

    if isBillePlateau(plateau, source) and isPositionVidePlateau(plateau, destination):
        deplacementHorizontal = abs(source[CONST.NCOL] - destination[CONST.NCOL])
        deplacementVertical = abs(source[CONST.NLINE] - destination[CONST.NLINE])
        MaxDep = getMaxDeplacementPlateau(plateau, source)

        if deplacementVertical < 2 and deplacementHorizontal < 2:
            return None

        if ((source[CONST.NLINE] == destination[CONST.NLINE] and deplacementHorizontal <= MaxDep)
                or (source[CONST.NCOL] == destination[CONST.NCOL] and deplacementVertical <= MaxDep)):
            return construireDeplacement_sub(plateau, source, destination)

        else:
            print("deplacement impossible, vérifier si vous ne déplacez pas diagonalement")
            return None


def appliquerDeplacementPlateau(plateau: list[list[dict[str, str] | None]], deplacement: dict) -> None:
    """
    Fonction appliquant le deplacement d'une bille
    :param plateau: terrain de jeu
    :param deplacement: deplacement de la bille
    :return: None
    """
    contenu = getBillePlateau(plateau, getSourcePositionDeplacement(deplacement))
    viderPositionPlateau(plateau, getSourcePositionDeplacement(deplacement))
    setBillePlateau(plateau, getDestinationPositionDeplacement(deplacement), contenu)

    for i in getListePositionsASupprimerDeplacement(deplacement):
        viderPositionPlateau(plateau, i)

    return None


def annulerDeplacementPlateau(plateau: list[list[dict[str, str] | None]], deplacement: dict[str, int]) -> None:
    """
    Fonction restaurant le déplacement précédent en pressant la touche 'u'
    :param plateau: terrrain de jeu
    :param deplacement: dictionnaire du deplacement effectué
    :return: rien
    """
    ListASuppr = deplacement[CONST.RM_LST]
    for i in ListASuppr :
        tuple, contenu = i
        setBillePlateau(plateau, tupleToPosition(tuple), construireBille(contenu))
    viderPositionPlateau(plateau, getDestinationPositionDeplacement(deplacement))
    return None


def getListeDeplacementPossible(plateau: list[list[dict[str, str] | None]], source: dict[str, int]) -> list:
    """
    Sous Fonction retourne les éventuelles directions possibles en fonction du type de la bille
    :param plateau: terrain de jeu
    :param source: position de la bille
    :return: liste des éventuelles directions possibles
    """
    directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
    if getBillePlateau(plateau, source)[CONST.PROPERTY] == CONST.TWO:
        directions.extend([(0, -3), (0, 3), (-3, 0), (3, 0)])
    elif getBillePlateau(plateau, source)[CONST.PROPERTY] == CONST.THREE:
        directions.extend([(0, -3), (0, 3), (-3, 0), (3, 0),(0, -4), (0, 4), (-4, 0), (4, 0)])
    return directions

def chercherDeplacementsPlateau(plateau: list[list[dict[str, str] | None]]) -> list:
    """
    Fonction recherche tous les déplacements possibles des billes sur le plateau
    :param plateau: terrain de jeu
    :return: la liste des déplacements possibles
    """
    deplacementPossible = []

    nbligne, nbcolonne = getDimensionsPlateau(plateau)
    for i in range(nbligne):
        for j in range(nbcolonne):
            if verifierPositionPlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j}) \
                    and isBillePlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j}):
                directions = getListeDeplacementPossible(plateau,{CONST.NLINE: i, CONST.NCOL: j})
                for n, b in directions:
                    if verifierPositionPlateau(plateau, {CONST.NLINE: i + n, CONST.NCOL: j + b}) \
                            and getDeplacementPlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j},
                                                      {CONST.NLINE: i + n, CONST.NCOL: j + b}) is not None:
                        deplacementPossible.append(getDeplacementPlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j},
                                                                         {CONST.NLINE: i + n, CONST.NCOL: j + b}))

    return deplacementPossible


def getScorePlateau(plateau: list[list[dict[str, str] | None]], centre: dict[str, int]) -> int:
    """
    Fonction qui détermine le score en fonction des positions finales des billes du jeu
    :param plateau: terrain de jeu
    :param centre: centre du terrain de jeu
    :return: le score
    """
    if not type_plateau(plateau):
        raise TypeError("getScorePlateau : le premier paramètre n’est pas un plateau")

    if not type_position(centre):
        raise TypeError("getScorePlateau : le second paramètre n’est pas une position")

    res = 0
    nbligne, nbcolonne = getDimensionsPlateau(plateau)
    compteur = 0

    for i in range(nbligne):
        for j in range(nbcolonne):
            if verifierPositionPlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j}) \
                    and getPropertyPlateau(plateau, {CONST.NLINE: i, CONST.NCOL: j}) == CONST.PEG:
                res += abs(i - centre[CONST.NLINE]) + abs(j - centre[CONST.NCOL])
                compteur += 1

            if compteur == 1 and plateau[centre[CONST.NLINE]][centre[CONST.NCOL]] == CONST.PEG:
                res = 0

    return res
