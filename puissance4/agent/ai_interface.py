from __future__ import annotations

from typing import TYPE_CHECKING

from puissance4.configs.parameters import (
    get_default_check_obvious_plays,
    get_default_player_symbol,
)
from puissance4.env.win_conditions import look_for_obvious_steps

if TYPE_CHECKING:
    from puissance4.env.grille import Grille


class InterfaceAI:
    def __init__(
        self,
        symbole: str | None = None,
        check_obvious_plays: bool | None = None,
    ) -> None:
        """Créer un joueur du symbole indiqué"""
        if symbole is not None:
            self.player: str = symbole
        else:
            self.player = get_default_player_symbol()

        if check_obvious_plays is not None:
            self.check_obvious_plays: bool = check_obvious_plays
        else:
            self.check_obvious_plays = get_default_check_obvious_plays()

    @classmethod
    def get_default_params(cls) -> dict[str, object]:
        params: dict[str, object] = {}
        params['player'] = get_default_player_symbol()
        params['check_obvious_plays'] = get_default_check_obvious_plays()

        return params

    def print(self) -> None:
        print()
        print(f'[AI] symbol = {self.player}')
        print(f'[AI] bias to obvious steps = {self.check_obvious_plays}')

    def play_without_bias(self, grille: Grille) -> int | None:
        raise NotImplementedError

    def simulate_end_game(self, grille: Grille) -> tuple[str, int | None]:
        raise NotImplementedError

    def load_model(self) -> None:
        print('Learner does not know how to load a trained model.')

    def save_model(self) -> None:
        print('Learner does not know how to save a trained model.')

    def play(self, grille: Grille) -> tuple[int | None, bool | None]:
        my_play: int | None
        is_forced_play: bool | None
        if self.check_obvious_plays:
            my_play, is_forced_play = self.play_with_bias(grille)
        else:
            my_play = self.play_without_bias(grille)
            is_forced_play = None  # We don't know since we don't check whether it would be a forced play.
        return my_play, is_forced_play

    def set_params(self, dico: dict[str, object]) -> None:
        for elem in dico:
            setattr(self, elem, dico[elem])
        return

    def set_all_parameters_to_default(self) -> None:
        self.set_params(self.get_default_params())
        return

    def play_with_bias(self, grille: Grille) -> tuple[int | None, bool]:
        """Jouer de façon biaisée : vérifier s'il est possible de gagner en un coup avant toute réflexion"""
        mon_coup_urgent = look_for_obvious_steps(
            grille,
            player_symbol=self.player,
            opponent_symbol=self.get_opponent_symbol(),
        )

        is_forced_play = bool(mon_coup_urgent is not None)

        my_play = mon_coup_urgent if is_forced_play else self.play_without_bias(grille)

        return my_play, is_forced_play

    def get_player_symbol(self) -> str:
        return self.player

    def get_opponent_symbol(self) -> str:
        return self.get_other_symbol(self.player)

    @staticmethod
    def get_other_symbol(symbole: str) -> str:
        """Passer du symbole d'un joueur au symbole de son adversaire"""
        if symbole == 'X':
            return 'O'
        else:
            return 'X'

    # noinspection PyPep8Naming
    def equalize_computing_resources(self, UCT_ai_instance: InterfaceAI) -> None:
        # Give the same computing resources to player X (UCT) and player O (InterfaceAI):
        try:
            self.check_obvious_plays = UCT_ai_instance.check_obvious_plays
        except AttributeError:
            print(
                'Equalization of computing resources failed: missing attributes from {}'.format(
                    repr(UCT_ai_instance),
                ),
            )
