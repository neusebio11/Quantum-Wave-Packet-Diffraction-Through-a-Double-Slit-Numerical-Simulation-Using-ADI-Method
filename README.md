# Quantum Wave Packet Diffraction Through a Double Slit

**Course:** Computational Methods in Engineering (FIS3022) — DFA–FCUP 2021–22  
**Author:** Nuno Filipe Aguiar Eusébio

---

## Overview

This project presents a full numerical simulation of the diffraction of a two-dimensional Gaussian wave packet through a double-slit barrier, governed by the **time-dependent Schrödinger equation (TDSE)**. The time evolution is carried out via the **Peaceman–Rachford Alternating Direction Implicit (ADI)** method — a second-order, unconditionally stable scheme that reduces the 2D problem to independent 1D tridiagonal systems solved via the Thomas algorithm.

Two distinct angles of incidence are studied and compared: **normal (perpendicular)** incidence and **oblique** incidence.

---

## Repository Structure

```
.
├── Quantum-Wave-Packet-Diffraction-Through-a-Double-Slit-Numerical-Simulation-Using-ADI-Method.ipynb       # Main simulation notebook
├── README.md                    # This file
├── figures/                     # All static output figures
│   ├── gaussian_wave_packet.png
│   ├── double_slit_potential.png
│   ├── adi_tridiagonal_structure.png
│   ├── perp_evolution_gallery.png
│   ├── perp_t0.png
│   ├── perp_tmid.png
│   ├── perp_tfinal.png
│   ├── oblique_evolution_gallery.png
│   ├── oblique_t0.png
│   ├── oblique_tmid.png
│   ├── oblique_tfinal.png
│   ├── comparison_perpendicular_oblique.png
│   ├── fringe_profile_comparison.png
│   └── norm_conservation.png
├── frames/
│   ├── perp/                    # Animation frames — perpendicular incidence
│   │   └── frame_XXXX.png
│   └── oblique/                 # Animation frames — oblique incidence
│       └── frame_XXXX.png
├── videos/                      # Generated MP4 animations
│   ├── diffraction_perp.mp4
│   └── diffraction_oblique.mp4

```

---

## Theoretical Background

### Time-Dependent Schrödinger Equation (TDSE)

In natural units (ℏ = 1, m = 1), the 2D TDSE is:

$$
i\,\frac{\partial\psi}{\partial t}
= \left[-\frac{1}{2}\left(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}\right) + V(x,y)\right]\psi
$$

The probability density |ψ|² is the physical observable; its integral over the domain is conserved under free evolution (norm conservation).

### Gaussian Wave Packet

$$
\psi(x,y,0) = \mathcal{N}\exp\!\left[ik_{0x}(x-x_0)+ik_{0y}(y-y_0)
-\frac{(x-x_0)^2+(y-y_0)^2}{2\sigma^2}\right]
$$

The group velocity is **v**_g = **k**_0 and the momentum-space width is Δk ~ 1/σ (Heisenberg).

### Double-Slit Diffraction

The barrier is an infinite potential (hard wall) everywhere except at two openings of width w centred at x_c ± d/2. After passing through both slits, the diffracted components interfere constructively and destructively. The fringe spacing is:

$$
\Delta x_{\rm fringe} = \frac{\lambda\,L}{d},
\qquad \lambda = \frac{2\pi}{|\mathbf{k}_0|}
$$

where L is the distance from the slit plane to the observation screen and d is the slit-centre separation.

### Peaceman–Rachford ADI Method

Splitting H = H_x + H_y and advancing in two half-steps of Δt/2 each:

**Half-step 1** (implicit in x):

$$
\left(I - \tfrac{i\Delta t}{4}\partial_{xx}\right)\psi^{n+1/2}
= \left(I + \tfrac{i\Delta t}{4}\partial_{yy}\right)\psi^n
$$

**Half-step 2** (implicit in y):

$$
\left(I - \tfrac{i\Delta t}{4}\partial_{yy}\right)\psi^{n+1}
= \left(I + \tfrac{i\Delta t}{4}\partial_{xx}\right)\psi^{n+1/2}
$$

Each half-step requires solving N independent tridiagonal systems of size N — handled in O(N) each via the **Thomas algorithm** with precomputed factorisation coefficients. Total cost: **O(N²) per time step**.

| Property | ADI (Peaceman–Rachford) |
|----------|------------------------|
| Stability | Unconditionally stable |
| Time accuracy | 2nd order, O(Δt²) |
| Space accuracy | 2nd order, O(h²) |
| Norm conservation | Yes (unitary, no potential) |
| CFL restriction | None |
| Per-step cost | O(N²) |

---

## Simulation Parameters

| Parameter | Value |
|-----------|-------|
| Grid N × N | 200 × 200 |
| Domain L | 60 a.u. |
| Grid spacing h | ≈ 0.30 a.u. |
| Wall position y_wall | 30 a.u. |
| Wall thickness | 1 a.u. |
| Slit width | 5 a.u. |
| Slit separation d | 10 a.u. |
| Time step Δt | 0.05 a.u. |
| Total steps | 600 |

---

## Figures and Results

### Initial Gaussian Wave Packet

![Gaussian Wave Packet](figures/gaussian_wave_packet.png)

The left panel shows the probability density |ψ|²; the right panel shows the phase arg(ψ). The carrier oscillation with wave-vector **k**₀ = (0, 3) is visible in the phase structure. The packet is centred at (30, 10) with σ = 4 a.u.

---

### Double-Slit Potential Barrier

![Double-Slit Potential](figures/double_slit_potential.png)

Left: binary transmission mask (black = wall, white = free). The two slits are centred at x = 25 and x = 35 a.u. Right: cross-section through the wall plane showing the slit openings. The geometry matches the problem specification: 1 a.u. thickness, 5 a.u. slit width, 10 a.u. slit separation.

---

### ADI Tridiagonal Matrix Structure

![ADI Matrix](figures/adi_tridiagonal_structure.png)

The tridiagonal matrices arising in each ADI half-step have main diagonal 1 + 2r and off-diagonals −r, where r = iΔt/(4h²). The purely imaginary r gives the complex (phase-rotating) character visible in the phase plot. The stability parameter |r| ≈ 0.138 — the ADI method remains stable for any value of |r|.

---

### Perpendicular Incidence — Time Evolution

![Perpendicular Gallery](figures/perp_evolution_gallery.png)

The five panels show the probability density at equally-spaced times from t = 0 to t = 30 a.u. The packet propagates upward (in y), diffracts through both slits, and produces a symmetric interference pattern above the barrier.

| Initial state | Mid-propagation | Final state |
|:---:|:---:|:---:|
| ![](figures/perp_t0.png) | ![](figures/perp_tmid.png) | ![](figures/perp_tfinal.png) |

---

### Oblique Incidence — Time Evolution

![Oblique Gallery](figures/oblique_evolution_gallery.png)

With k₀ₓ = 2 and k₀ᵧ = 3 (θ ≈ 33.7°), the packet drifts laterally while propagating towards the barrier. After passing through the slits, the interference pattern is shifted to the right and the fringe intensities are asymmetric — the hallmark of oblique-incidence diffraction.

| Initial state | Mid-propagation | Final state |
|:---:|:---:|:---:|
| ![](figures/oblique_t0.png) | ![](figures/oblique_tmid.png) | ![](figures/oblique_tfinal.png) |

---

### Side-by-Side Comparison

![Comparison](figures/comparison_perpendicular_oblique.png)

Direct comparison of the final probability densities for both incidence angles. The perpendicular case (left) is symmetric; the oblique case (right) shows a shifted central maximum and unequal fringe intensities on the two sides.

---

### Fringe Profile Analysis

![Fringe Profiles](figures/fringe_profile_comparison.png)

Horizontal cross-sections of |ψ|² at y = 50 a.u. (20 a.u. above the wall) for both simulations. The fringe spacing in the perpendicular case is annotated with the theoretical prediction Δx = λL/d, where λ = 2π/k₀ᵧ ≈ 2.09 a.u., L = 20 a.u., d = 10 a.u. → Δx ≈ 4.19 a.u. The oblique profile shows a clear lateral shift of the central maximum and asymmetric side lobes.

---

### Norm Conservation

![Norm Conservation](figures/norm_conservation.png)

The integrated probability ∫|ψ|² dx dy remains exactly 1 before the packet reaches the barrier. At wall-crossing (t ≈ 10 a.u.), the norm drops sharply as the fraction of the wave that hits the solid wall is absorbed. The final transmitted fraction reflects the effective transmission through both slits.

---

## Videos

Animations are generated directly within the notebook (cell **"Video Generation"**). Run this cell after the simulation cells to produce MP4 videos saved to the `videos/` directory. The notebook uses `matplotlib.animation` with `ffmpeg` as the backend writer.

### Perpendicular Incidence

![Perpendicular Final State](figures/perp_tfinal.png)

> **Video:** `videos/diffraction_perp.mp4`  
> 12 fps, H.264 encoding, 31 frames covering t = 0 → 30 a.u.

### Oblique Incidence

![Oblique Final State](figures/oblique_tfinal.png)

> **Video:** `videos/diffraction_oblique.mp4`  
> 12 fps, H.264 encoding, 31 frames covering t = 0 → 30 a.u.

---

## Dependencies

```
numpy
matplotlib
scipy           # Used by the video generation cell (image resizing)
Pillow          # Used by the video generation cell to reload frames
ffmpeg          # Required for video output (matplotlib animation backend)
```

The core TDSE solver (Thomas algorithm + ADI) is implemented from scratch — no external numerical libraries beyond NumPy are used.
