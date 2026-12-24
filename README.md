# Quantum-Enhanced Optical Interferometry for Ultra-High-Resolution Astronomical Imaging

A Python simulation framework comparing **quantum entanglement-assisted optical interferometry** against **classical direct combination** and **classical heterodyne detection** for ultra-high-resolution (milliarcsecond-scale) astronomical imaging.

![Simulation Comparison](assets/simulation_results.png)
*(Note: Replace `assets/simulation_results.png` with the path to your output figure in the repo)*

---

## 📌 Overview

Long-baseline optical interferometry promises micro- to milliarcsecond angular resolution (\(\theta \sim \lambda / B\)), enabling direct imaging of stellar surfaces, exoplanets, and active galactic nuclei. However, physical transmission losses in optical fibers limit baseline lengths \(B\) in conventional direct detection, while classical heterodyne detection suffers from fundamental quantum vacuum fluctuations (shot noise) at optical frequencies (\(h\nu \gg k_B T\)).

This project models Earth-rotation aperture synthesis and visibility estimation across three detection paradigms:
1. **Direct Detection (Ideal Lossless Baseline):** Coherent optical beam combination without transmission loss, serving as the theoretical upper bound on image fidelity.
2. **Entanglement-Assisted Interferometry:** Distributed single-photon entangled states (following the Gottesman–Jennewein–Croke protocol) interfere locally with incoming astronomical photons at each telescope station, bypassing fiber transmission loss while suppressing vacuum shot noise.
3. **Classical Heterodyne Detection:** Mixing incoming starlight with a local laser oscillator at each station, demonstrating severe signal-to-noise degradation and background speckle noise caused by local-oscillator vacuum fluctuations.

---

## 📊 Key Results & Simulation Output

The simulation reconstructs a synthetic **triple point-source system** (a bright central source at \((0, 0)\text{ mas}\) with two fainter off-axis companions) sampled over a sparse telescope array:

* **Panel 1 (`uv coverage`):** Spatial frequency sampling \((u, v)\) in Mega-wavelengths (\(\text{M}\lambda\)) generated via Earth-rotation aperture synthesis.
* **Panel 2 (`direct`):** High-contrast, low-noise reconstruction representing lossless optical interferometry.
* **Panel 3 (`entangled`):** Entanglement-assisted reconstruction closely matching direct detection fidelity by preserving complex visibility phase and amplitude without physical optical links.
* **Panel 4 (`heterodyne`):** Degraded reconstruction exhibiting strong background noise ripples due to quantum shot noise at optical wavelengths.

---

## 🛠️ Tech Stack & Dependencies

* **Core Scientific Computing:** `NumPy`, `SciPy` (2D FFTs, visibility gridding, optimization)
* **Astrophysics & Interferometry:** `Astropy` (coordinates, units, FITS handling) *(optional: `eht-imaging`)*
* **Quantum Optics Modeling:** `QuTiP` (quantum state evolution, POVM measurements, noise channels)
* **Visualization:** `Matplotlib`

---

## 🚀 Getting Started

### Prerequisites
Ensure you have Python 3.9+ installed. Clone the repository and install the required packages:

```bash
git clone https://github.com<your-username>/Quantum-enhanced-optical-interferometry-for-ultra-high-resolution-astronomical-imaging.git
cd Quantum-enhanced-optical-interferometry-for-ultra-high-resolution-astronomical-imaging
pip install numpy scipy matplotlib astropy qutip
```

### Running the Simulation
```bash
python main.py
```

---

## 📂 Repository Structure

```text
├── assets/                  # Output figures and simulation plots
├── src/
│   ├── uv_sampling.py       # Telescope array geometry and Earth-rotation (u, v) track generation
│   ├── quantum_models.py    # Visibility estimation for direct, entangled, and heterodyne protocols
│   └── reconstruction.py    # Inverse Fourier transform and image deconvolution
├── main.py                  # Main execution script generating the 4-panel comparison
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## 📚 Theoretical References

1. Gottesman, D., Jennewein, T., & Croke, S. (2012). *Longer-Baseline Telescopes Using Quantum Repeaters*. Physical Review Letters, 109(7), 070503.
2. Khabiboulline, E. T., Borregaard, J., De Greve, K., & Lukin, M. D. (2019). *Optical Interferometry with Quantum Networks*. Physical Review Letters, 123(7), 070504.
3. Tsang, M. (2011). *Quantum Nonlocality in Weak-Thermal-Light Interferometry*. Physical Review Letters, 107(27), 270402.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
