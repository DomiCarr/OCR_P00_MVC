"""Point d'entrée."""

from models.deck import Deck

from controllers.base import Controller
from controllers.evaluate import CheckerRankAndSuitIndex

from views.base import Views
from views.player import PlayerView
from views.broadcast import BroadcastView
from views.internet import InternetStreamingView


def main():
    # ----------------------------------------------------------------
    # INSTANCIATION DES OBJETS
    # ----------------------------------------------------------------

    # Instancie la classe Deck, qui hérite de list,
    # et crée un jeu de 52 cartes mélangées à partir de RANKS et SUITS.
    deck = Deck()

    # Crée une instance de PlayerView qui gère l'interaction avec le joueur
    # (par exemple, demander les noms, afficher les cartes, annoncer le gagnant).
    # Cette vue sera l'interface principale (active).
    active_view = PlayerView()

    # passive_views regroupe plusieurs façons d’afficher ou diffuser l’état du jeu.
    # C’est un tuple d’objets "vues" différentes, par exemple :
    # - active_view : l’interface principale avec le joueur.
    # - BroadcastView() : diffusion sur écran TV.
    # - InternetStreamingView() : diffusion en streaming Internet.
    #
    # Cela permet d’envoyer les informations à plusieurs endroits en même temps,
    # sans que le joueur ait besoin d’interagir avec chaque vue.
    #
    # Ce fonctionnement suit le patron "Observer" où plusieurs observateurs reçoivent les mises à jour.

    passive_views = (active_view, BroadcastView(), InternetStreamingView())

    # L’instance views permet d’afficher les informations à la fois dans la vue active
    # et dans toutes les vues passives.
    # Cela évite d’appeler chaque vue séparément, ce qui simplifie le code.
    views = Views(active_view, passive_views)

    # Instancie la stratégie d'évaluation des mains des joueurs.
    # Cette classe, définie dans evaluate.py, compare les cartes en priorité par leur rang
    # (deux, trois, ..., roi, as), puis par leur couleur (diamonds, coeurs, piques, carreaux)
    # pour déterminer quel joueur a la meilleure carte.
    # Cette séparation permet d’isoler la logique de comparaison du reste de l’application,
    # facilitant la maintenance et la possibilité de changer la méthode d’évaluation sans toucher au contrôleur ou aux vues.
    checker = CheckerRankAndSuitIndex()

    # Instancie le contrôleur principal du jeu avec :
    # - deck : le paquet de cartes à distribuer
    # - views : les interfaces d’interaction (joueur, diffusion, internet)
    # - checker : la stratégie d’évaluation pour déterminer le gagnant
    game = Controller(deck, views, checker)

    # ----------------------------------------------------------------
    # EXECUTION DU PROGRAMME
    # ----------------------------------------------------------------

    # Lance la boucle principale du jeu :
    # - récupération des joueurs,
    # - distribution et affichage des cartes,
    # - évaluation des mains,
    # - affichage du gagnant,
    # - proposition de rejouer.
    game.run()


# Point d'entrée du programme.
# Si ce fichier est exécuté directement,
# on lance la fonction main() pour démarrer le jeu.
if __name__ == "__main__":
    main()
