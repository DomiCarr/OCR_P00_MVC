"""Définition des classes permettant d’évaluer les mains des joueurs."""

from typing import List

from models.card import RANKS, SUITS
from models.player import Player


class CheckerRankAndSuitIndex:
    """
    Stratégie d’évaluation des joueurs basée sur la comparaison de leurs cartes.

    Cette classe propose une méthode `check` qui détermine le gagnant parmi une liste
    de joueurs, en fonction d’une règle spécifique de comparaison des cartes.
    """

    def check(self, players: List[Player]) -> str:
        """
        Compare les cartes des joueurs pour déterminer le gagnant.

        La comparaison s’effectue d’abord sur le rang des cartes (deux, trois, ..., roi, as),
        puis, si deux cartes ont le même rang, la couleur (diamonds, coeurs, piques, carreaux)
        est utilisée comme critère de départage, en suivant l’ordre défini dans RANKS et SUITS.

        Args:
            players (List[Player]): Liste des joueurs avec chacun une carte.

        Returns:
            str: Le nom du joueur dont la carte est la plus forte selon ces critères.
        """
        # Initialisation : on prend le premier joueur comme référence pour la comparaison.
        last_player = players[0]

        # Initialisation : On considère le premier joueur comme le meilleur candidat .
        best_candidate = players[0]


        # Parcourt les joueurs à partir du deuxième pour comparer leurs cartes
        # avec celle du meilleur joueur actuel.
        for player in players[1:]:
            # Chaque joueur possède une seule carte (index 0).
            # On récupère la carte du joueur courant et celle du joueur précédent.
            player_card = player.hand[0]
            last_player_card = last_player.hand[0]

            # Calcule un score sous forme de tuple :
            # (indice du rang, indice de la couleur).
            # Cela permet une comparaison directe avec les opérateurs > et ==.
            score = (RANKS.index(player_card.rank), SUITS.index(player_card.suit))
            last_score = (
                RANKS.index(last_player_card.rank),
                SUITS.index(last_player_card.suit),
            )

            # Si les deux cartes ont le même rang,
            # on compare les couleurs pour départager.
            if score[0] == last_score[0]:
                if score[1] > last_score[1]:
                    best_candidate = player
            # Sinon, la carte avec le rang le plus élevé l’emporte.
            elif score[0] > last_score[0]:
                best_candidate = player

            # Met à jour le joueur précédent pour la prochaine comparaison.
            last_player = player

        # Retourne le nom du joueur avec la meilleure carte.
        return best_candidate.name
