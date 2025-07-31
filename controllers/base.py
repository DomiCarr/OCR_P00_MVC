"""Définit le contrôleur principal du jeu."""

from typing import List
from models.deck import Deck
from models.player import Player


class Controller:
    """
    Contrôleur principal du jeu.

    Cette classe orchestre l'ensemble de la partie :
    - elle gère les joueurs,
    - elle distribue les cartes,
    - elle utilise une stratégie pour évaluer les mains,
    - elle interagit avec les vues pour afficher les résultats.
    """

    def __init__(self, deck: Deck, view, checker_strategy):
        """
        Constructeur de la classe Controller.

        Initialise les éléments essentiels du contrôleur :
        - deck : le paquet de cartes (type Deck)
        - view : l’interface utilisateur (vue principale et vues secondaires)
        - checker_strategy : la stratégie utilisée pour évaluer les cartes et désigner le gagnant
        """

        # Liste des joueurs. Vide au départ, remplie via get_players().
        self.players: List[Player] = []

        # Le paquet de cartes utilisé pendant la partie.
        self.deck = deck

        # Vue principale et vues passives (joueur, TV, Internet).
        self.view = view

        # Stratégie d’évaluation pour désigner un gagnant.
        self.checker_strategy = checker_strategy

    def get_players(self):
        """
        Demande les noms des joueurs via la vue, jusqu’à en avoir 5.
        La saisie s'arrête si un nom vide est fourni.
        """
        while len(self.players) < 5:  # nombre magique de joueurs autorisés
            name = self.view.prompt_for_player()
            if not name:
                return
            player = Player(name)
            self.players.append(player)

    def evaluate_game(self):
        """
        Évalue les cartes des joueurs en utilisant la stratégie choisie.
        Returns:
            str: Le nom du joueur gagnant.
        """
        return self.checker_strategy.check(self.players)

    def rebuild_deck(self):
        """
        Remet les cartes des joueurs dans le paquet et le mélange.

        Toutes les cartes sont remises face cachée.
        """
        for player in self.players:
            while player.hand:
                card = player.hand.pop()
                card.is_face_up = False
                self.deck.append(card)
        self.deck.shuffle()

    def start_game(self):
        """
        Mélange le paquet et distribue une carte à chaque joueur.
        """
        self.deck.shuffle()
        for player in self.players:
            card = self.deck.draw_card()
            if card:
                player.hand.append(card)

    def run(self):
        """
        Gère l'ensemble du déroulement d'une partie.

        Étapes :
        1. Demande les noms des joueurs
        2. Boucle principale :
           - distribue les cartes,
           - affiche les mains face cachée,
           - retourne les cartes,
           - affiche les mains retournées,
           - affiche le gagnant,
           - demande si on veut recommencer,
           - remet les cartes dans le paquet.
        """
        # Étape 1 : Demande des noms
        self.get_players()

        running = True
        while running:
            # Étape 2.1 : Lancement d’une nouvelle manche
            self.start_game()

            # Étape 2.2 : Affiche les cartes face cachée de chaque joueur
            for player in self.players:
                self.view.show_player_hand(player.name, player.hand)

            # Étape 2.3 : Attente d'une confirmation pour retourner les cartes
            self.view.prompt_for_flip_cards()

            # Étape 2.4 : Retourne toutes les cartes et les affiche
            for player in self.players:
                for card in player.hand:
                    card.is_face_up = True
                self.view.show_player_hand(player.name, player.hand)

            # Étape 2.5 : Évaluation des mains et affichage du gagnant
            self.view.show_winner(self.evaluate_game())

            # Étape 2.6 : Demande si on veut recommencer une partie
            running = self.view.prompt_for_new_game()

            # Étape 2.7 : Réinitialisation du paquet pour la manche suivante
            self.rebuild_deck()
