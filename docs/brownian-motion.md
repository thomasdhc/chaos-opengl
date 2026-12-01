# Brownian motion

Start with **one particle and 10 time steps** in two spatial dimensions.
Including its starting position, this gives **11 plotted positions**.
Unlike the deterministic logistic map, Brownian motion is a random process.

## Model

The particle starts at the origin `(x₀, y₀) = (0, 0)`. Each coordinate follows
an independent standard Brownian motion. Over a time interval `Δt`, each
coordinate's displacement has a normal distribution with mean zero and
variance `Δt`. Displacements over non-overlapping intervals are independent.

To sample this model at discrete times:

```text
xₖ = xₖ₋₁ + √Δt Zₓ,ₖ
yₖ = yₖ₋₁ + √Δt Zᵧ,ₖ,     k = 1, …, 10
```

- `k`: time-step index.
- `Δt`: time between samples; here, `Δt = 1` in model time units.
- `(xₖ, yₖ)`: particle position at step k, sampled at time `k Δt`.
- `Zₓ,ₖ`, `Zᵧ,ₖ`: independent draws from the standard normal distribution
  `N(0, 1)`, independent across both coordinates and time steps.

Each displacement is added to the previous position. Mean-zero displacements
favor no direction; they do not require this short path to return to the origin.
This is standard two-dimensional Brownian motion, without drift or physical-unit
scaling.

## One sampled path

![One Brownian particle in two spatial dimensions over 10 steps](graphs/brownian_motion.png)

Both axes are **spatial coordinates**: horizontal is x and vertical is y.
There is **no time axis**. Each dot is a sampled position, including the initial
dot at `(0, 0)`. The start and end are labeled, and the connected dots follow
sampling order. Equal axis scales preserve the geometry of the motion.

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
