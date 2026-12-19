import random
import unittest

import puissance4
from puissance4.agent.ai import AI
from puissance4.agent.mc import MC
from puissance4.agent.uct import UCT
from puissance4.env.grille import Grille

EMPTY_ROWS = ['.......'] * 6


def make_grille(rows: list[str]) -> Grille:
    grille = Grille()
    grille.set_grid([list(row) for row in rows])
    return grille


class TestBiasedPlay(unittest.TestCase):
    def test_immediate_win_is_played(self) -> None:
        rows = list(EMPTY_ROWS)
        rows[5] = 'XXX....'
        ai = AI('X')
        my_play, is_forced_play = ai.play(make_grille(rows))
        self.assertEqual(my_play, 3)
        self.assertTrue(is_forced_play)

    def test_opponent_immediate_win_is_blocked(self) -> None:
        rows = list(EMPTY_ROWS)
        rows[5] = 'OOO....'
        ai = AI('X')
        my_play, is_forced_play = ai.play(make_grille(rows))
        self.assertEqual(my_play, 3)
        self.assertTrue(is_forced_play)

    def test_unbiased_play_returns_an_allowed_step(self) -> None:
        random.seed(42)
        ai = AI('X')
        ai.check_obvious_plays = False
        grille = make_grille(list(EMPTY_ROWS))
        my_play, is_forced_play = ai.play(grille)
        self.assertIn(my_play, grille.look_for_allowed_steps())
        self.assertIsNone(is_forced_play)


class TestMonteCarloValuation(unittest.TestCase):
    def test_winning_action_has_the_best_valuation(self) -> None:
        mc = MC('X')
        stats: dict[int | None, dict[str, int]] = {
            3: {'X': 5, 'O': 0, 'draw': 0},
            1: {'X': 1, 'O': 4, 'draw': 0},
        }
        valuation, best_action = mc.post_process_monte_carlo(stats, 'X')
        self.assertEqual(best_action, 3)
        self.assertGreater(valuation, 0)

    def test_valuations_reflect_win_rates(self) -> None:
        mc = MC('X')
        stats: dict[int | None, dict[str, int]] = {
            3: {'X': 5, 'O': 0, 'draw': 0},
            1: {'X': 1, 'O': 4, 'draw': 0},
        }
        valuations = mc.find_grid_valuations_for_first_actions(stats, 'X')
        self.assertGreater(valuations[3], valuations[1])
        self.assertLess(valuations[1], 0)

    def test_no_decisive_simulation_gives_zero_valuation(self) -> None:
        mc = MC('X')
        stats: dict[int | None, dict[str, int]] = {
            2: {'X': 0, 'O': 0, 'draw': 0},
        }
        valuations = mc.find_grid_valuations_for_first_actions(stats, 'X')
        self.assertEqual(valuations[2], 0)


class TestUCT(unittest.TestCase):
    def setUp(self) -> None:
        random.seed(42)

    def test_immediate_win_is_played(self) -> None:
        rows = list(EMPTY_ROWS)
        rows[5] = 'XXX....'
        uct = UCT('X')
        my_play, is_forced_play = uct.play(make_grille(rows))
        self.assertEqual(my_play, 3)
        self.assertTrue(is_forced_play)

    def test_uct_beats_random_player(self) -> None:
        _, num_victories, _ = puissance4.prepare_and_train(
            trainer_choice='Random',
            num_parties_jouees=20,
        )
        learner_wins = (
            num_victories[('learner', 'X')] + num_victories[('learner', 'O')]
        )
        trainer_wins = (
            num_victories[('trainer', 'X')] + num_victories[('trainer', 'O')]
        )
        self.assertGreater(learner_wins, trainer_wins)


if __name__ == '__main__':
    unittest.main()
