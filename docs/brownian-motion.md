# Brownian motion

Start with **one particle and 10 time steps** in two spatial dimensions.
Including its starting position, this gives **11 plotted positions**.
Unlike the deterministic logistic map, Brownian motion is a random process.

## Model

The particle starts at the origin `(x₀, y₀) = (0, 0)`. Each coordinate follows
an independent Brownian motion with diffusion coefficient `D`. Over a time
interval `Δt`, each coordinate's displacement has a normal distribution with
mean zero and variance `2D Δt`. Displacements over non-overlapping intervals
are independent.

To sample this model at discrete times:

```text
xₖ = xₖ₋₁ + √(2D Δt) Zₓ,ₖ
yₖ = yₖ₋₁ + √(2D Δt) Zᵧ,ₖ,     k = 1, …, 10
```

- `k`: time-step index.
- `Δt`: time between samples; here, `Δt = 1` in model time units.
- `D`: diffusion coefficient; default `D = 0.5` in model position units²/time unit.
- `(xₖ, yₖ)`: particle position at step k, sampled at time `k Δt`.
- `Zₓ,ₖ`, `Zᵧ,ₖ`: independent draws from the standard normal distribution
  `N(0, 1)`, independent across both coordinates and time steps.

Each displacement is added to the previous position. Mean-zero displacements
favor no direction; they do not require this short path to return to the origin.
This is two-dimensional Brownian motion, without drift or physical-unit scaling.

## One sampled path

![One Brownian particle in two spatial dimensions over 10 steps](graphs/brownian_motion.png)

Both axes are **spatial coordinates**: horizontal is x and vertical is y.
There is **no time axis**. Each dot is a sampled position, including the initial
dot at `(0, 0)`. The start and end are labeled, and the connected dots follow
sampling order. Equal axis scales preserve the geometry of the motion.

Straight lines connect the dots for readability; they do not reconstruct the
Brownian motion between samples. The increments give exact samples of the
model at these times, not its complete continuous path.

The simulation uses NumPy's `default_rng` with **seed 42**, making this example
reproducible. A different seed would produce a different path.

## Five particles from the same position

![Five Brownian particles in two spatial dimensions over 20 steps](graphs/brownian_particles.png)

Here, **5 independent particles each take 20 steps**, all starting at `(0, 0)`.
Each path has **21 sampled positions**, including its start: 105 samples in
all, with the five starting samples overlapping at the origin.

Each color identifies one particle. Small dots mark sampled positions, colored
X markers mark endpoints, and the black dot marks the shared start. Both axes
remain spatial coordinates with equal scales; there is no time axis.

The same update rule applies for `k = 1, …, 20`, with `Δt = 1`. Every particle,
coordinate, and time step uses a fresh independent normal draw. Sharing a
starting position does not make the subsequent paths identical. Seed 42 makes
the entire five-particle example reproducible.

### D = 8/3

![Five Brownian particles with D = 8/3](graphs/brownian_particles_d8_3.png)

Same starting position and 20 steps; `D = 8/3` with seed 43 for fresh,
independent normal draws, rather than reusing seed 42.
Each graph's axis ranges fit its own paths, with equal x/y scales.

## Reproduce

From the repository root, using Python 3 with NumPy and Matplotlib:

```bash
python scripts/brownian_motion.py
python scripts/brownian_particles.py
```

The first script saves `docs/graphs/brownian_motion.png`. The second saves
`docs/graphs/brownian_particles.png` and `docs/graphs/brownian_particles_d8_3.png`.
Each script accepts `--output PATH`; the second also accepts
`--comparison-output PATH`.
