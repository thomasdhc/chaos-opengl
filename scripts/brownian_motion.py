"""Generate the three two-dimensional Brownian-motion experiments."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


TIME_STEP = 1.0
D = 0.5
DEFAULT_SEED = 42
DEFAULT_OUTPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "docs/graphs"


@dataclass(frozen=True)
class Experiment:
    particles: int
    steps: int
    diffusion_coefficient: float
    seed: int
    filename: str


EXPERIMENTS = (
    Experiment(1, 10, D, DEFAULT_SEED, "brownian_motion.png"),
    Experiment(5, 20, D, DEFAULT_SEED, "brownian_particles.png"),
    Experiment(5, 20, 8 / 3, 43, "brownian_particles_d8_3.png"),
)


def sample_paths(particles=1, steps=10, diffusion_coefficient=D, seed=DEFAULT_SEED):
    """Return (particles, steps + 1, 2) positions, all starting at the origin."""
    rng = np.random.default_rng(seed)
    increments = rng.normal(
        0.0, np.sqrt(2 * diffusion_coefficient * TIME_STEP), size=(particles, steps, 2)
    )
    starts = np.zeros((particles, 1, 2))
    return np.concatenate((starts, np.cumsum(increments, axis=1)), axis=1)


def plot_experiment(experiment, output_directory=DEFAULT_OUTPUT_DIRECTORY):
    paths = sample_paths(
        particles=experiment.particles, steps=experiment.steps,
        diffusion_coefficient=experiment.diffusion_coefficient, seed=experiment.seed,
    )
    single = experiment.particles == 1
    fig, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    for particle, positions in enumerate(paths, start=1):
        style = {"color": "#286a9b"} if single else {
            "markersize": 3, "linewidth": 1.2, "label": f"Particle {particle}",
        }
        line, = ax.plot(positions[:, 0], positions[:, 1], marker="o", **style)
        if single:
            ax.annotate("Start", positions[0], xytext=(7, 7), textcoords="offset points")
            ax.annotate("End", positions[-1], xytext=(7, 7), textcoords="offset points")
        else:
            ax.scatter(*positions[-1], marker="X", s=65, color=line.get_color(), zorder=3)
    if single:
        title = (f"One Brownian particle in 2D · {experiment.steps} steps "
                 f"· seed {experiment.seed}")
    else:
        ax.scatter(0, 0, color="black", s=45, zorder=4)
        ax.annotate("Shared start", (0, 0), xytext=(7, 7), textcoords="offset points")
        ax.legend()
        coefficient = Fraction(experiment.diffusion_coefficient).limit_denominator()
        title = (f"{experiment.particles} Brownian particles in 2D · {experiment.steps} steps\n"
                 f"D = {coefficient} · seed {experiment.seed}")
    ax.set(title=title, xlabel="Position x (model units)", ylabel="Position y (model units)")
    ax.set_aspect("equal", adjustable="datalim")
    ax.margins(0.15)
    ax.grid(alpha=0.2)
    output = Path(output_directory) / experiment.filename
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=200)
    plt.close(fig)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-directory", type=Path, default=DEFAULT_OUTPUT_DIRECTORY)
    args = parser.parse_args()
    for experiment in EXPERIMENTS:
        print(plot_experiment(experiment, args.output_directory))


if __name__ == "__main__":
    main()
