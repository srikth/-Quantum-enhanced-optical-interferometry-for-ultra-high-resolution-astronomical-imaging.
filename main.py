
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
MAS = np.pi / 180 / 3600 / 1000
WAVELENGTH = 550e-9
NPIX, PIX = 64, 0.05                       # image size, mas per pixel
STARS = [(0.0, 0.0, 1.0), (0.6, 0.3, 0.5), (-0.4, -0.7, 0.25)]  # x, y, flux

EPS = 0.01          # photons per mode (weak thermal source)
FIDELITY = 0.9      # quality of the distributed entanglement
PHOTONS = 2000      # detected photons per visibility point


def uv_coverage(lat=30, dec=20):
    """uv points (wavelengths) from Earth rotation over +/- 4 hours."""
    east_north = np.array([[0, 0], [90, 20], [-70, 60], [30, -150],
                           [-220, -80], [260, 190]], dtype=float)
    lat, dec = np.radians([lat, dec])
    hours = np.radians(np.linspace(-4, 4, 25) * 15)
    uv = []
    for i in range(len(east_north)):
        for j in range(i + 1, len(east_north)):
            e, n = east_north[j] - east_north[i]
            x, y, z = -n * np.sin(lat), e, n * np.cos(lat)
            for h in hours:
                u = np.sin(h) * x + np.cos(h) * y
                v = (-np.sin(dec) * np.cos(h) * x
                     + np.sin(dec) * np.sin(h) * y + np.cos(dec) * z)
                uv.append((u, v))
    return np.array(uv) / WAVELENGTH


def visibilities(uv):
    total = sum(s[2] for s in STARS)
    return sum(f * np.exp(-2j * np.pi * MAS * (uv[:, 0] * x + uv[:, 1] * y))
               for x, y, f in STARS) / total


def add_noise(vis, method):
    base = np.sqrt(2 / PHOTONS)            # ideal direct interference
    sigma = {"direct": base,
             "entangled": base * np.sqrt(2) / FIDELITY,
             "heterodyne": base / np.sqrt(EPS)}[method]
    noise = rng.normal(0, sigma, (2, vis.size))
    return vis + noise[0] + 1j * noise[1]


def clean(uv, vis, gain=0.1, iterations=300):
    axis = (np.arange(NPIX) - NPIX // 2) * PIX
    x, y = np.meshgrid(axis, axis)
    xy = np.stack([x.ravel(), y.ravel()])
    kernel = np.exp(2j * np.pi * MAS * (uv @ xy))        # (points, pixels)
    dirty = (vis @ kernel).real / vis.size
    residual, model = dirty.copy(), np.zeros(NPIX**2)
    for _ in range(iterations):
        k = np.argmax(residual)
        if residual[k] <= 0:
            break
        beam = (np.conj(kernel[:, k]) @ kernel).real / vis.size
        flux = gain * residual[k]
        model[k] += flux
        residual -= flux * beam
    # restore with a Gaussian beam
    width = 0.08
    idx = np.flatnonzero(model)
    image = sum(model[i] * np.exp(-((x - xy[0, i])**2 + (y - xy[1, i])**2)
                                  / (2 * width**2)) for i in idx)
    return image + residual.reshape(NPIX, NPIX)


def main():
    uv = uv_coverage()
    truth = visibilities(uv)
    bmax = np.hypot(*uv.T).max() * WAVELENGTH
    print(f"Longest projected baseline: {bmax:.0f} m, "
          f"resolution ~{WAVELENGTH / bmax / MAS:.2f} mas "
          f"(single 8 m telescope: {1.22 * WAVELENGTH / 8 / MAS:.0f} mas)")

    reference = clean(uv, truth)
    images = {}
    for method in ("direct", "entangled", "heterodyne"):
        images[method] = clean(uv, add_noise(truth, method))
        err = np.sqrt(np.mean((images[method] - reference)**2))
        print(f"{method:11s} image RMS error: {err:.4f}")

    fig, axes = plt.subplots(1, 4, figsize=(18, 4.5))
    axes[0].plot(*(np.hstack([uv.T, -uv.T]) / 1e6), ".", ms=2)
    axes[0].set(title="uv coverage", xlabel="u (Mλ)", ylabel="v (Mλ)", aspect="equal")
    half = NPIX * PIX / 2
    for ax, (name, img) in zip(axes[1:], images.items()):
        ax.imshow(img, origin="lower", cmap="inferno", extent=[-half, half] * 2)
        ax.set(title=name, xlabel="mas")
    fig.tight_layout()
    fig.savefig("quantum_imaging_results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
