"""Checks for the shared Brownian sampler and experiment configurations."""

import unittest

import numpy as np

from brownian_motion import D, DEFAULT_SEED, EXPERIMENTS, TIME_STEP, sample_paths


class BrownianMotionTests(unittest.TestCase):
    def test_ten_steps_include_initial_position(self):
        paths = sample_paths()
        self.assertEqual(paths.shape, (1, 11, 2))
        np.testing.assert_array_equal(paths[0, 0], [0.0, 0.0])
        self.assertTrue(np.isfinite(paths).all())

    def test_positions_accumulate_normal_increments(self):
        paths = sample_paths()
        expected = np.random.default_rng(DEFAULT_SEED).normal(
            0.0, np.sqrt(2 * D * TIME_STEP), size=(1, 10, 2)
        )
        np.testing.assert_allclose(np.diff(paths, axis=1), expected)

    def test_seed_reproduces_paths(self):
        for particles, steps in ((1, 10), (5, 20)):
            with self.subTest(particles=particles, steps=steps):
                first = sample_paths(particles=particles, steps=steps)
                repeated = sample_paths(particles=particles, steps=steps)
                different = sample_paths(particles=particles, steps=steps, seed=43)
                np.testing.assert_array_equal(first, repeated)
                self.assertFalse(np.array_equal(first, different))

    def test_five_particles_share_initial_position(self):
        paths = sample_paths(particles=5, steps=20)
        self.assertEqual(paths.shape, (5, 21, 2))
        np.testing.assert_array_equal(paths[:, 0], np.zeros((5, 2)))
        self.assertTrue(np.isfinite(paths).all())

    def test_particles_use_fresh_normal_draws(self):
        paths = sample_paths(particles=5, steps=20)
        expected = np.random.default_rng(DEFAULT_SEED).normal(
            0.0, np.sqrt(2 * D * TIME_STEP), size=(5, 20, 2)
        )
        np.testing.assert_allclose(np.diff(paths, axis=1), expected)
        self.assertEqual(np.unique(paths.reshape(5, -1), axis=0).shape[0], 5)

    def test_diffusion_scales_paths_when_seed_is_reused(self):
        baseline = sample_paths(particles=5, steps=20)
        comparison = sample_paths(particles=5, steps=20, diffusion_coefficient=8 / 3)
        np.testing.assert_allclose(comparison, baseline * np.sqrt((8 / 3) / D))

    def test_comparison_uses_new_normal_draws(self):
        baseline = sample_paths(particles=5, steps=20)
        experiment = EXPERIMENTS[2]
        comparison = sample_paths(
            particles=experiment.particles, steps=experiment.steps,
            diffusion_coefficient=experiment.diffusion_coefficient, seed=experiment.seed,
        )
        self.assertEqual(comparison.shape, (5, 21, 2))
        np.testing.assert_array_equal(comparison[:, 0], np.zeros((5, 2)))
        expected = np.random.default_rng(43).normal(
            0.0, np.sqrt(2 * (8 / 3) * TIME_STEP), size=(5, 20, 2)
        )
        np.testing.assert_allclose(np.diff(comparison, axis=1), expected)
        self.assertFalse(np.allclose(comparison, baseline * np.sqrt((8 / 3) / D)))

    def test_experiment_settings_and_filenames_are_preserved(self):
        settings = [
            (e.particles, e.steps, e.diffusion_coefficient, e.seed, e.filename)
            for e in EXPERIMENTS
        ]
        self.assertEqual(settings, [
            (1, 10, 0.5, 42, "brownian_motion.png"),
            (5, 20, 0.5, 42, "brownian_particles.png"),
            (5, 20, 8 / 3, 43, "brownian_particles_d8_3.png"),
        ])


if __name__ == "__main__":
    unittest.main()
