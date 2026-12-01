# Fractal dimension: the Koch curve and a branching canopy

## What is a Koch curve?

Start with a straight line segment. Then:

1. Divide it into three equal parts.
2. Replace the middle part with two sides of an equilateral triangle, forming
   an outward bump. Leave out the triangle's base.
3. Repeat this rule on every resulting segment.

Each segment becomes **four segments, each one-third as long**. The ideal Koch
curve is the limit of repeating this construction indefinitely; any finite
stage is an approximation. Applying the construction outward to all three
sides of an equilateral triangle produces the **Koch snowflake**.

## Why is its dimension between 1 and 2?

For these self-similar examples, shrink a copy to one-third of its original
size in each spatial direction. How many copies rebuild the whole object?

| Object | Copies needed | Dimension |
| --- | --- | --- |
| Line segment | 3, placed end to end | 1 |
| Filled square | 9, arranged in a 3 × 3 grid | 2 |
| Koch curve | 4, arranged along its bends | Between 1 and 2 |

The dimension is the exponent relating the shrink factor to the copy count:

```text
3ᴰ = number of copies
```

For a line, `3¹ = 3`; for a square, `3² = 9`. For the Koch curve:

```text
3ᴰ = 4
D = log(4) / log(3) ≈ 1.262
```

The Koch curve contains four smaller copies of itself, each scaled by 1/3.
Its repeated bends give it more fine-scale detail than an ordinary line,
but less than a filled square, as measured by this scaling rule.

## A fractal canopy

Start with a trunk. At its tip, add two branches, each scaled to a fraction
`r` of the trunk's length. Repeat the same branching rule at every new tip.
The ideal canopy is the limit of this process, including its limiting tips.

Each split starts **two smaller copies of the branching structure**, each
scaled by `r`. The magnification factor is therefore `1/r`. Using the same
copy-count rule as for the Koch curve:

```text
(1/r)ᴰ = 2
2rᴰ = 1
D = log(2) / log(1/r)
```

The **2 counts the copies**; `r` is their scale factor. Neither is the
topological dimension. For comparison, the Koch curve has four copies scaled
by `1/3`, so its equation can also be written `4(1/3)ᴰ = 1`.

For a canopy with `r = 0.6`:

```text
D = log(2) / log(1/0.6) ≈ 1.357
D_T = 1
```

This assumes the smaller copies are sufficiently separated for the similarity
dimension to apply. The canopy remains topologically tree-like, with
`D_T = 1`, while its repeated branching gives `D ≈ 1.357`. The trunk itself
contributes dimension 1; here, the branching dimension is larger.

## What does D > D_T mean?

`D_T` is topological dimension: a curve has `D_T = 1`, while a surface has
`D_T = 2`. The Koch curve remains topologically a curve, with `D_T = 1`,
but its fractal dimension is `D ≈ 1.262`.

Here, `D > D_T` expresses geometric complexity beyond the object's topological
dimension. This is a classic criterion for a fractal, though modern usage
is broader.

This dimension `D` is dimensionless. It is separate from the **diffusion
coefficient D** in [our Brownian-motion model](brownian-motion.md), which has
units of position²/time and controls how quickly particles spread.
