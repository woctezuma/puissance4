import io
import unittest
from unittest.mock import patch

from puissance4.training import print_stats


class TestPrintStats(unittest.TestCase):
    def test_consistent_stats(self) -> None:
        num_victories = {'draw': 1, ('learner', 'X'): 3, ('trainer', 'O'): 2}
        num_victories_per_symbol = {'X': 3, 'O': 2, 'draw': 1}
        num_victories_per_player = {'learner': 3, 'trainer': 2, 'draw': 1}
        with patch('sys.stdout', new=io.StringIO()):
            is_consistent = print_stats(
                num_victories,
                num_victories_per_symbol,
                num_victories_per_player,
            )
        self.assertTrue(is_consistent)

    def test_inconsistent_stats(self) -> None:
        num_victories = {'draw': 0, ('learner', 'X'): 3, ('trainer', 'O'): 2}
        num_victories_per_symbol = {'X': 3, 'O': 2, 'draw': 0}
        num_victories_per_player = {'learner': 3, 'trainer': 1, 'draw': 0}
        with patch('sys.stdout', new=io.StringIO()):
            is_consistent = print_stats(
                num_victories,
                num_victories_per_symbol,
                num_victories_per_player,
            )
        self.assertFalse(is_consistent)

    def test_zero_games_do_not_raise(self) -> None:
        num_victories = {'draw': 0}
        num_victories_per_symbol = {'X': 0, 'O': 0, 'draw': 0}
        num_victories_per_player = {'learner': 0, 'trainer': 0, 'draw': 0}
        with patch('sys.stdout', new=io.StringIO()) as mock_stdout:
            is_consistent = print_stats(
                num_victories,
                num_victories_per_symbol,
                num_victories_per_player,
            )
        self.assertTrue(is_consistent)
        self.assertIn('winrate = 0.50', mock_stdout.getvalue())


if __name__ == '__main__':
    unittest.main()
