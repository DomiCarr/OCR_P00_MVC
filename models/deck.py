"""Définition du jeu de cartes (Deck)."""

# Import de 'Optional' depuis le module 'typing' pour indiquer
# qu'une variable ou valeur de retour peut être d'un certain type ou None.
# Par exemple, une fonction retournant 'Optional[Card]' peut renvoyer
# un objet Card ou None si aucune carte n'est disponible.
from typing import Optional

import random

from .card import RANKS, SUITS, Card


class Deck(list):
    """Un jeu de cartes à jouer, hérité de la liste Python."""

    def __init__(self):
        """
        Constructeur pour créer un jeu complet de cartes.

        Initialise le jeu en créant une carte pour chaque combinaison
        de rangs (RANKS) et couleurs (SUITS), puis mélange le jeu.
        """
        for rank in RANKS:
            for suit in SUITS:
                card = Card(suit, rank)
                self.append(card)  # Ajoute chaque carte au jeu
        self.shuffle()  # Mélange le jeu après création

    def shuffle(self):
        """
        Mélange aléatoirement le jeu de cartes en place.
        """
        random.shuffle(self)

    def draw_card(self) -> Optional[Card]:
        """
        Pioche (retire et renvoie) la carte du dessus du jeu.

        Returns:
            Card : La carte du dessus si le jeu n'est pas vide.
            None : Si le jeu est vide (plus aucune carte).
        """
        try:
            return self.pop()  # Retire et renvoie la dernière carte de la liste
        except IndexError:
            # Le jeu est vide, impossible de piocher une carte
            return None
