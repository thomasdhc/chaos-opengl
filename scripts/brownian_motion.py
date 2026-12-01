"""Plot one Brownian particle in two spatial dimensions over 10 time steps."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


STEPS = 10
TIME_STEP = 1.0
D = 0.5
DEFAULT_SEED = 42
DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "docs/graphs/brownian_motion.png"


def sample_path(seed=DEFAULT_SEED, steps=STEPS, diffusion_coefficient=D):
    """Return steps + 1 (x, y) positions, starting at the origin."""
    rng = np.random.default_rng(seed)
    increments = rng.normal(0.0, np.sqrt(2 * diffusion_coefficient * TIME_STEP), size=(steps, 2))
    return np.vstack((np.zeros((1, 2)), np.cumsum(increments, axis=0)))


def plot_path(output=DEFAULT_OUTPUT):
    positions = sample_path()
    fig, ax = plt.subplots(figsize=(8, 6), layout="constrained")
    ax.plot(positions[:, 0], positions[:, 1], marker="o", color="#286a9b")
    ax.annotate("Start", positions[0], xytext=(7, 7), textcoords="offset points")
    ax.annotate("End", positions[-1], xytext=(7, 7), textcoords="offset points")
    ax.set(
        title=f"One Brownian particle in 2D · {STEPS} steps · seed {DEFAULT_SEED}",
        xlabel="Position x (model units)",
        ylabel="Position y (model units)",
    )
    ax.set_aspect("equal", adjustable="datalim")
    ax.margins(0.15)
    ax.grid(alpha=0.2)
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=200)
    plt.close(fig)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(plot_path(args.output))


if __name__ == "__main__":
    main()
