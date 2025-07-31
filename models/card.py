"""Définition des cartes."""

# Constantes pour les couleurs (suits) et les rangs (ranks)
SUITS = ("diamonds", "coeurs", "piques", "carreaux")
RANKS = (
    "deux",
    "trois",
    "quatre",
    "cinq",
    "six",
    "sept",
    "huit",
    "neuf",
    "dix",
    "valet",
    "reine",
    "roi",
    "ace",
)


class Card:
    """Classe représentant une carte à jouer avec une couleur (suit) et un rang (rank)."""

    def __init__(self, suit, rank):
        """
        Constructeur : appelé automatiquement lors de la création d'une instance Card.
        Initialise la couleur et le rang de la carte, et définit la carte face cachée par défaut.
        Args:
            suit (str): La couleur de la carte (ex : 'coeurs', 'piques').
            rank (str): Le rang de la carte (ex : 'dix', 'roi').
        """
        self.suit = suit
        self.rank = rank
        self.is_face_up = False  # La carte est initialement face cachée

        # Calcule et stocke l’indice du rang de la carte dans la constante RANKS.
        # Permet d’attribuer un score numérique au rang pour comparer les cartes.
        self._rank_score = RANKS.index(self.rank)

        # Calcule et stocke l’indice de la couleur (suit) dans la constante SUITS.
        # Permet d’attribuer un score numérique a suit pour comparer les cartes.
        self._suit_score = SUITS.index(self.suit)

    def __str__(self):
        """
        Renvoie une représentation texte conviviale de la carte.
        Créer un affichage élégant de l'objet
        Exemple : 'dix de coeurs'
        """
        return f"{self.rank} de {self.suit}"

    def __repr__(self):
        """
        Renvoie une représentation texte destinée aux développeurs.
        Donne des informations précises sur l'objet
        Ici, on réutilise simplement le résultat de __str__.
        """
        return str(self)

    def __lt__(self, other: "Card"):
        """
        Méthode spéciale __lt__ ("less than") utilisée pour comparer deux cartes avec l’opérateur '<'.

        Cette méthode permet de définir un ordre entre deux objets Card, utile pour :
        - les opérations de tri (ex: sorted(liste_de_cartes)),
        - les comparaisons directes (ex: carte1 < carte2).

        Elle compare d'abord les rangs puis la couleur en cas d’égalité.

        Résultat :
        - Retourne True si la carte courante est strictement inférieure à l’autre selon ces critères.
        - Retourne False sinon.
        """
        if self._rank_score != other._rank_score:
            # renvoir le résultat de (self._rank_score < other._rank_score): True ou False
            return self._rank_score < other._rank_score

        # renvoir le résultat de (self._suit_score < other._suit_score): True ou False
        return self._suit_score < other._suit_score