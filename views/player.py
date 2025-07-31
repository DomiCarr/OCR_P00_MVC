"""Vue du joueur pour interaction via la console."""


class PlayerView:
    """
    Gère l'interaction avec l'utilisateur via la console pour un seul joueur.
    Cette classe s'occupe de demander le nom du joueur, afficher sa main,
    gérer le retournement des cartes, annoncer le gagnant et proposer une nouvelle partie.
    """

    def prompt_for_player(self):
        """
        Demande à l'utilisateur de saisir le nom du joueur au clavier.

        Returns:
            str | None : Le nom saisi, ou None si la saisie est vide
                         (pour signaler la fin de l'ajout de joueurs).
        """
        name = input("Tapez le nom du joueur : ")
        if not name:
            return None
        return name

    def show_player_hand(self, name, hand):
        """
        Affiche la main du joueur dans la console.

        Args:
            name (str) : Le nom du joueur.
            hand (List[Card]) : La liste des cartes dans la main du joueur.

        Si une carte est face visible, elle est affichée en utilisant sa méthode __str__.
        Quand on fait print(card), Python appelle implicitement card.__str__()
        pour obtenir une chaîne adaptée à l'affichage.

        Si une carte est face cachée, on affiche "(carte face cachée)".
        """
        print(f"[Joueur {name}]")
        for card in hand:
            if card.is_face_up:
                print(card)  # appelle card.__str__() en interne
            else:
                print("(carte face cachée)")

    def prompt_for_flip_cards(self):
        """
        Met le jeu en pause et attend que l'utilisateur appuie sur Entrée
        avant de retourner les cartes.

        Returns:
            bool : Toujours True pour continuer le jeu.
        """
        print()
        input("Prêt à retourner les cartes ? Appuyez sur Entrée pour continuer...")
        return True

    def show_winner(self, name):
        """
        Annonce le gagnant au joueur.

        Args:
            name (str) : Le nom du joueur gagnant.
        """
        print(f"Bravo {name} !")

    def prompt_for_new_game(self):
        """
        Demande à l'utilisateur s'il souhaite rejouer une partie.

        Returns:
            bool : False si l'utilisateur tape 'n', True sinon (Entrée incluse).
        """
        print("Souhaitez-vous refaire une partie ?")
        choice = input("Y/n : ")
        if choice.lower() == "n":
            return False
        return True
