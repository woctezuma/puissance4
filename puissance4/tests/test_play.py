import io
import random
import unittest
from unittest.mock import patch

from puissance4 import play_now
from puissance4.agent.ai import AI
from puissance4.play import main, play_versus_ai


class TestPlayNow(unittest.TestCase):
    def setUp(self) -> None:
        random.seed(42)

    def test_human_quits_immediately(self) -> None:
        with (
            patch('builtins.input', return_value='q'),
            patch('sys.stdout', new=io.StringIO()) as mock_stdout,
        ):
            play_now()
        self.assertIn('Game quit by the human player.', mock_stdout.getvalue())

    def test_human_plays_then_quits(self) -> None:
        with (
            patch('builtins.input', side_effect=['a', 'b', 'q']),
            patch('sys.stdout', new=io.StringIO()) as mock_stdout,
        ):
            play_now()
        self.assertIn('Game quit by the human player.', mock_stdout.getvalue())

    def test_main_returns_true(self) -> None:
        with (
            patch('builtins.input', return_value='q'),
            patch('sys.stdout', new=io.StringIO()),
        ):
            self.assertTrue(main())


class TestPlayVersusAI(unittest.TestCase):
    def setUp(self) -> None:
        random.seed(42)

    def test_full_game_reaches_an_end(self) -> None:
        moves = ['a', 'b', 'c', 'd', 'e', 'f', 'g'] * 10

        def fake_input(prompt: str) -> str:
            if moves:
                return moves.pop(0)
            return 'q'

        with (
            patch('builtins.input', side_effect=fake_input),
            patch('sys.stdout', new=io.StringIO()) as mock_stdout,
        ):
            play_versus_ai(AI())

        output = mock_stdout.getvalue()
        self.assertTrue(
            'Winner = ' in output
            or 'Draw after' in output
            or 'Game quit by the human player.' in output,
        )


if __name__ == '__main__':
    unittest.main()
