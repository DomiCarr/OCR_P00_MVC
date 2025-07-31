"""Vue de base pour gérer plusieurs vues et synchroniser les affichages."""


class Views:
    """
    Gère la vue active (interaction directe avec l'utilisateur) et les vues passives (affichages secondaires ou externes).
    """

    def __init__(self, active_view, views):
        """
        Initialise l'objet Views.

        Args:
            active_view : vue principale avec laquelle l'utilisateur interagit directement (ex: console).
            views : tuple ou  liste de vues passives qui affichent ou diffusent l'état du jeu sans interaction directe.
        """
        self.active_view = active_view  # Vue principale, utilisée pour les interactions utilisateur (saisie, confirmation).
        self.views = views              # Vues passives, utilisées pour diffuser les informations (ex : écran TV, streaming Internet).

    def prompt_for_player(self):
        """
        Demande à la vue active d'obtenir le nom du joueur.
        Cette méthode ne sollicite que la vue active car elle requiert une saisie utilisateur.
        """
        return self.active_view.prompt_for_player()

    def show_player_hand(self, name, hand):
        """
        Affiche la main du joueur dans toutes les vues passives.
        Ici, on appelle toutes les vues passives, ce qui permet par exemple
        d'afficher la main sur un écran TV et en streaming en même temps,
        sans nécessiter d'interaction utilisateur.
        """
        for view in self.views:
            view.show_player_hand(name, hand)

    def prompt_for_flip_cards(self):
        """
        Demande à la vue active la validation pour retourner les cartes.
        Cela implique une interaction utilisateur, donc seule la vue active est sollicitée.
        """
        return self.active_view.prompt_for_flip_cards()

    def show_winner(self, name):
        """
        Affiche le nom du gagnant sur toutes les vues passives.
        Permet d'annoncer le résultat à tous les canaux de diffusion simultanément.
        """
        for view in self.views:
            view.show_winner(name)

    def prompt_for_new_game(self):
        """
        Demande à la vue active si l'utilisateur souhaite rejouer.
        Comme cette étape demande une saisie utilisateur, elle passe uniquement par la vue active.
        """
        return self.active_view.prompt_for_new_game()