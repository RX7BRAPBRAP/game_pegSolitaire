# Model/Bille.py
#

from Model.Consts import CONST
from Model.debug import debug

#
# La bille
#
# L'objet bille va représenter à la fois la bille du jeu et le "trou" sans bille !
#
# La bille sera représentée par un dictionnaire.
# Une bille pourra être :
#   - vide (absence de bille) : CONST.EMPTY
#   - normale : CONST.PEG
#   - bille pouvant passer par-dessus au plus deux billes : CONST.TWO
#   - bille pouvant passer par-dessus au plus trois billes : CONST.THREE
#   - bille entraînant ses voisines de gauche et droite dans la suppression : CONST.HORIZONTAL
#   - bille entraînant ses voisines de bas et haut dans la suppression : CONST.VERTICAL
#   - bille entraînant toutes ses voisines (gauche, droite, bas et haut) dans la suppression : CONST.BOTH
# Cet état est sauvegardé dans la clé :
#   - CONST.PROPERTY
#
# Toutes les propriétés possibles sont énumérées dans l'ensemble' CONST.PROPERTIES
#


def type_bille(bille: dict) -> bool:
    """
    Permet de vérifier si l'argument peut correspondre ou non à une bille

    :param bille: Objet dont on veut tester le type
    :return: True s'il s'agit d'une bille, False sinon.
    """
    if type(bille) is not dict:
        debug(f"La bille {bille} n'est pas un dictionnaire")
        return False
    if CONST.PROPERTY not in bille:
        debug("La clé const.PROPERTY n'est pas dans le dictionnaire")
        return False
    if bille[CONST.PROPERTY] not in CONST.PROPERTIES:
        debug(f"La valeur {bille[CONST.PROPERTY]} ne fait pas partie des propriétés {CONST.PROPERTIES}")
        return False
    return True


#commenter les fonctions + revenir sur "qualité du code" de chaque fonction
def construireBille(propriete: str = CONST.PEG) -> dict[str,str] :
    """
    Fonction permettant de construire une bille avec la propriété donnée
    :param propriete: Propriété de la bille à construire (par défaut, simple bille)
    :return: Dictionnaire représentant une bille
    :raise TypeError: Si le paramètre n’est pas une chaîne de caractères
    :raise ValueError: Si le paramètre ne correspond pas à une propriété
    """
    if type(propriete) is not str:
        raise TypeError("Construire bille: Le paramètre n’est pas une chaîne de caractères")

    if propriete not in CONST.PROPERTIES :
        raise ValueError(f"construireBille : la propriété {propriete} n’est pas reconnue")

    bille = dict()
    bille[CONST.PROPERTY] = propriete
    return bille

def construireVide() -> dict :
    """
    Fonction permettant de construire le vide d'une bille
    :return: Dictionnaire représentant une bille "vide"
    """
    bille = dict()
    bille[CONST.PROPERTY] = CONST.EMPTY
    return bille

def getPropertyBille(bille : dict[str,str]) -> str :
    """
    Fonction permettant de connaitre la propriété d'une bille
    :param bille: Objet dont on veut connaître l'état
    :return: La propriété de la bille
    :raise TypeError : vérifie si le paramètre est une bille
    """
    if not type_bille(bille) :
        raise TypeError("getPropertyBille : Le paramètre n’est pas une bille")

    prop = bille[CONST.PROPERTY]

    return prop


def setPropertyBille(bille : dict[str,str], propriete: str) -> None:
    """
    Fonction permettant de modifier la propriété d'une bille
    :param bille: Objet dont on veut changer l'état
    :param propriete: type qu'on veut attribuer à la bille
    :raise TypeError : si le premier paramètre n'est pas une bille
    :raise TypeError : si le second paramètre n'est pas de type str
    :raise ValueError : si le second paramètre est une propriété
    :return: None
    """
    if type_bille(bille) is False :
        raise TypeError("setPropertyBille : Le premier paramètre n’est pas une bille")

    if type(propriete) is not str :
        raise TypeError("sePropertyBille : Le second paramètre n'est pas une chaîne de caractères")

    if propriete not in CONST.PROPERTIES :
        raise ValueError(f"Le second paramètre {propriete} n’est pas une propriété")

    bille[CONST.PROPERTY] = propriete

    return None