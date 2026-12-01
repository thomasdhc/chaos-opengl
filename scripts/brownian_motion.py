"""Plot one standard Brownian particle over 10 time steps."""

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


STEPS = 10
TIME_STEP = 1.0
DEFAULT_SEED = 42
DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "docs/graphs/brownian_motion.png"


def sample_path(seed=DEFAULT_SEED):
    """Return sample times and positions, including the initial position zero."""
    rng = np.random.default_rng(seed)
    increments = rng.normal(0.0, np.sqrt(TIME_STEP), size=STEPS)
    times = np.arange(STEPS + 1) * TIME_STEP
    positions = np.concatenate(([0.0], np.cumsum(increments)))
    return times, positions


def plot_path(output=DEFAULT_OUTPUT):
    times, positions = sample_path()
    fig, ax = plt.subplots(figsize=(8, 5), layout="constrained")
    ax.axhline(0, color="gray", linewidth=0.8, alpha=0.5)
    ax.plot(times, positions, marker="o", color="#286a9b")
    ax.set(
        title=f"One Brownian particle · {STEPS} time steps · seed {DEFAULT_SEED}",
        xlabel="Time t (model units)",
        ylabel="Position B(t) (model units)",
        xticks=times,
    )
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
