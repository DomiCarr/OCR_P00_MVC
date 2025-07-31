"""Modèles Player et Hand.

Définit la classe Player représentant un joueur,
et la classe Hand, une liste spécialisée pour contenir les cartes d’un joueur.
"""

from typing import List

from .card import Card


class Hand(list):
    """
    Représente la main d’un joueur.

    La classe Hand hérite de la classe intégrée list de Python,
    ce qui lui confère toutes les fonctionnalités d’une liste normale
    (ajout, retrait, parcours des éléments).

    Cependant, elle restreint les éléments ajoutés à des objets de type Card uniquement.
    Tenter d’ajouter un autre type lève une erreur ValueError,
    ce qui garantit que seules des cartes peuvent être contenues dans la main.

    Ainsi, Hand est une liste spéciale conçue pour contenir uniquement des cartes,
    tout en profitant de la puissance et simplicité des listes Python.
    """


    def append(self, object):
        """
        Ajoute une carte à la main.
        Vérifie que l’objet que l’on essaie d’ajouter est une instance de la classe Card

        Args:
            object (Card): La carte à ajouter.

        Raises:
            ValueError: Si l’objet n’est pas une instance de Card.
        """
        if not isinstance(object, Card):
            raise ValueError("Vous ne pouvez ajouter que des cartes !")
        return super().append(object)


class Player:
    """
    Représente un joueur dans le jeu.

    Attributs :
        name (str) : Le nom du joueur.
        hand (Hand) : Les cartes détenues par le joueur.
    """

    def __init__(self, name: str):
        """
        Initialise un joueur avec un nom et une main vide.

        Args:
            name (str) : Le nom du joueur.
        """
        self.name = name
        self.hand: List[Card] = Hand()

