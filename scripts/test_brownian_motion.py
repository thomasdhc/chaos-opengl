"""Checks for the single- and five-particle Brownian examples."""

import unittest

import numpy as np

from brownian_motion import D, DEFAULT_SEED, STEPS, TIME_STEP, sample_path
from brownian_particles import COMPARISON_D, COMPARISON_SEED, sample_particles


class BrownianMotionTests(unittest.TestCase):
    def test_ten_steps_include_initial_position(self):
        positions = sample_path()
        self.assertEqual(positions.shape, (11, 2))
        np.testing.assert_array_equal(positions[0], [0.0, 0.0])
        self.assertTrue(np.isfinite(positions).all())

    def test_positions_accumulate_normal_increments(self):
        positions = sample_path()
        expected = np.random.default_rng(DEFAULT_SEED).normal(
            0.0, np.sqrt(2 * D * TIME_STEP), size=(STEPS, 2)
        )
        np.testing.assert_allclose(np.diff(positions, axis=0), expected)

    def test_seed_reproduces_path(self):
        first = sample_path()
        repeated = sample_path()
        different = sample_path(seed=DEFAULT_SEED + 1)
        np.testing.assert_array_equal(first, repeated)
        self.assertFalse(np.array_equal(first, different))


class BrownianParticlesTests(unittest.TestCase):
    def test_five_particles_share_initial_position(self):
        paths = sample_particles()
        self.assertEqual(paths.shape, (5, 21, 2))
        np.testing.assert_array_equal(paths[:, 0], np.zeros((5, 2)))
        self.assertTrue(np.isfinite(paths).all())

    def test_particles_use_fresh_normal_draws(self):
        paths = sample_particles()
        expected = np.random.default_rng(DEFAULT_SEED).normal(
            0.0, np.sqrt(2 * D * TIME_STEP), size=(5, 20, 2)
        )
        np.testing.assert_allclose(np.diff(paths, axis=1), expected)
        self.assertEqual(np.unique(paths.reshape(5, -1), axis=0).shape[0], 5)

    def test_diffusion_scales_paths_when_seed_is_reused(self):
        baseline = sample_particles()
        comparison = sample_particles(diffusion_coefficient=COMPARISON_D)
        np.testing.assert_allclose(comparison, baseline * np.sqrt(COMPARISON_D / D))
        np.testing.assert_array_equal(comparison[:, 0], np.zeros((5, 2)))

    def test_comparison_uses_new_normal_draws(self):
        baseline = sample_particles()
        comparison = sample_particles(
            seed=COMPARISON_SEED, diffusion_coefficient=COMPARISON_D
        )
        self.assertEqual(comparison.shape, (5, 21, 2))
        np.testing.assert_array_equal(comparison[:, 0], np.zeros((5, 2)))
        expected = np.random.default_rng(COMPARISON_SEED).normal(
            0.0, np.sqrt(2 * COMPARISON_D * TIME_STEP), size=(5, 20, 2)
        )
        np.testing.assert_allclose(np.diff(comparison, axis=1), expected)
        self.assertFalse(np.allclose(comparison, baseline * np.sqrt(COMPARISON_D / D)))

    def test_seed_reproduces_all_paths(self):
        np.testing.assert_array_equal(sample_particles(), sample_particles())
        self.assertFalse(np.array_equal(
            sample_particles(), sample_particles(seed=DEFAULT_SEED + 1)
        ))


if __name__ == "__main__":
    unittest.main()
