# Brownian motion

Start with **one particle and 10 time steps** in one spatial dimension.
Including its starting position, this gives **11 plotted positions**.
Unlike the deterministic logistic map, Brownian motion is a random process.

## Model

Standard Brownian motion starts at `B(0) = 0`. Over a time interval `Δt`,
its displacement has a normal distribution with mean zero and variance `Δt`.
Displacements over non-overlapping intervals are independent.

To sample this model at discrete times:

```text
B₀ = 0
tₖ = k Δt
Bₖ = Bₖ₋₁ + √Δt Zₖ,     k = 1, …, 10
```

- `k`: time-step index.
- `Δt`: time between samples; here, `Δt = 1` in model time units.
- `tₖ`: time of the kth sample.
- `Bₖ`: particle position at that time, relative to its starting point.
- `Zₖ`: an independent draw from the standard normal distribution `N(0, 1)`.

Each displacement is added to the previous position. Mean-zero displacements
favor neither direction; they do not require this short path to return to zero.
This is standard Brownian motion, without drift or physical-unit scaling.

## One sampled path

![One Brownian particle over 10 time steps](graphs/brownian_motion.png)

The horizontal axis is **time**, not another spatial direction. The vertical
axis is the particle's **one-dimensional position**. Each dot is a sampled
position, including the initial dot at `(0, 0)`.

Straight lines connect the dots for readability; they do not reconstruct the
Brownian motion between samples. The increments give exact samples of the
standard model at these times, not its complete continuous path.

The simulation uses NumPy's `default_rng` with **seed 42**, making this example
reproducible. A different seed would produce a different path.

## Reproduce

From the repository root, using Python 3 with NumPy and Matplotlib:

```bash
python scripts/brownian_motion.py
```

The figure is saved to `docs/graphs/brownian_motion.png`. Use `--output PATH`
to save it elsewhere.
