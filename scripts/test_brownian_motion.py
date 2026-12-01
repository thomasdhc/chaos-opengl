"""Checks for the one-particle, 10-step Brownian example."""

import unittest

import numpy as np

from brownian_motion import DEFAULT_SEED, STEPS, TIME_STEP, sample_path


class BrownianMotionTests(unittest.TestCase):
    def test_ten_steps_include_initial_position(self):
        positions = sample_path()
        self.assertEqual(positions.shape, (11, 2))
        np.testing.assert_array_equal(positions[0], [0.0, 0.0])
        self.assertTrue(np.isfinite(positions).all())

    def test_positions_accumulate_normal_increments(self):
        positions = sample_path()
        expected = np.random.default_rng(DEFAULT_SEED).normal(
            0.0, np.sqrt(TIME_STEP), size=(STEPS, 2)
        )
        np.testing.assert_allclose(np.diff(positions, axis=0), expected)

    def test_seed_reproduces_path(self):
        first = sample_path()
        repeated = sample_path()
        different = sample_path(seed=DEFAULT_SEED + 1)
        np.testing.assert_array_equal(first, repeated)
        self.assertFalse(np.array_equal(first, different))


if __name__ == "__main__":
    unittest.main()
