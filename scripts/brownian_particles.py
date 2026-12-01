"""Plot five independent Brownian particles over 20 steps from the same origin."""

import argparse
from fractions import Fraction
from pathlib import Path

from brownian_motion import D, DEFAULT_SEED, sample_path
import matplotlib.pyplot as plt
import numpy as np


PARTICLES = 5
STEPS = 20
COMPARISON_D = 8 / 3
AXIS_LIMIT = 16
DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "docs/graphs/brownian_particles.png"
COMPARISON_OUTPUT = DEFAULT_OUTPUT.with_name("brownian_particles_d8_3.png")


def sample_particles(seed=DEFAULT_SEED, diffusion_coefficient=D):
    """Return five paths using fresh independent draws from one random stream."""
    rng = np.random.default_rng(seed)
    return np.stack([
        sample_path(seed=rng, steps=STEPS, diffusion_coefficient=diffusion_coefficient)
        for _ in range(PARTICLES)
    ])


def plot_particles(output=DEFAULT_OUTPUT, diffusion_coefficient=D):
    paths = sample_particles(diffusion_coefficient=diffusion_coefficient)
    fig, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    for particle, positions in enumerate(paths, start=1):
        line, = ax.plot(
            positions[:, 0], positions[:, 1], marker="o", markersize=3,
            linewidth=1.2, label=f"Particle {particle}",
        )
        ax.scatter(*positions[-1], marker="X", s=65, color=line.get_color(), zorder=3)
    ax.scatter(0, 0, color="black", s=45, zorder=4)
    ax.annotate("Shared start", (0, 0), xytext=(7, 7), textcoords="offset points")
    ax.set(
        title=(f"{PARTICLES} Brownian particles in 2D · {STEPS} steps\n"
               f"D = {Fraction(diffusion_coefficient).limit_denominator()} · seed {DEFAULT_SEED}"),
        xlabel="Position x (model units)",
        ylabel="Position y (model units)",
        xlim=(-AXIS_LIMIT, AXIS_LIMIT),
        ylim=(-AXIS_LIMIT, AXIS_LIMIT),
    )
    ax.set_aspect("equal", adjustable="box")
    ax.grid(alpha=0.2)
    ax.legend()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=200)
    plt.close(fig)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--comparison-output", type=Path, default=COMPARISON_OUTPUT)
    args = parser.parse_args()
    print(plot_particles(args.output))
    print(plot_particles(args.comparison_output, diffusion_coefficient=COMPARISON_D))


if __name__ == "__main__":
    main()
