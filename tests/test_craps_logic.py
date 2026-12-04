import unittest

from craps_logic import CrapsGame


class CrapsGameTests(unittest.TestCase):
    def test_natural_wins_on_come_out_roll(self):
        game = CrapsGame()
        result = game.roll(3, 4)
        self.assertEqual(result.status, "win")
        self.assertTrue(game.is_over)

    def test_craps_loses_on_come_out_roll(self):
        for dice in ((1, 1), (1, 2), (6, 6)):
            with self.subTest(dice=dice):
                game = CrapsGame()
                result = game.roll(*dice)
                self.assertEqual(result.status, "lose")
                self.assertTrue(game.is_over)

    def test_point_is_established(self):
        game = CrapsGame()
        result = game.roll(2, 3)
        self.assertEqual(result.status, "point")
        self.assertEqual(game.point, 5)
        self.assertFalse(game.is_over)

    def test_matching_point_wins(self):
        game = CrapsGame()
        game.roll(2, 3)  # Point = 5
        result = game.roll(1, 4)
        self.assertEqual(result.status, "win")
        self.assertTrue(game.is_over)

    def test_seven_after_point_loses(self):
        game = CrapsGame()
        game.roll(2, 3)  # Point = 5
        result = game.roll(3, 4)
        self.assertEqual(result.status, "lose")
        self.assertTrue(game.is_over)

    def test_other_total_keeps_round_active(self):
        game = CrapsGame()
        game.roll(2, 3)  # Point = 5
        result = game.roll(2, 2)
        self.assertEqual(result.status, "continue")
        self.assertFalse(game.is_over)

    def test_invalid_die_value_is_rejected(self):
        game = CrapsGame()
        for value in (0, 7, -1, "3", True):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    game.roll(value, 2)

    def test_finished_round_requires_reset(self):
        game = CrapsGame()
        game.roll(3, 4)
        with self.assertRaises(RuntimeError):
            game.roll(2, 2)
        game.reset()
        self.assertFalse(game.is_over)
        self.assertIsNone(game.point)


if __name__ == "__main__":
    unittest.main()
