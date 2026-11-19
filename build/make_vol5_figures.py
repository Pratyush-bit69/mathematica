#!/usr/bin/env python3
"""Generate 4 publication-grade 3-panel figures (Figures 13-16) for Volume V."""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle, Arc

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets", "img", "figures"))
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.edgecolor": "#444c5c",
    "axes.linewidth": 0.85,
    "grid.color": "#d5dae3",
    "grid.linestyle": "--",
    "grid.linewidth": 0.65,
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#ffffff",
})

BLUE = "#2457a6"
RED = "#c23528"
GREEN = "#1d6b59"
GOLD = "#b07616"
SLATE = "#4b5563"


def make_fig13():
    fig, axes = plt.subplots(1, 3, figsize=(14.0, 3.25), dpi=180)
    fig.subplots_adjust(left=0.04, right=0.985, top=0.86, bottom=0.17, wspace=0.28)

    # 13A: Two-community graph + Fiedler cut
    ax = axes[0]
    rng = np.random.default_rng(7)
    ang = np.linspace(0, 2 * np.pi, 6, endpoint=False)
    c1 = np.column_stack([-1.35 + 0.62 * np.cos(ang), 0.68 * np.sin(ang)])
    c2 = np.column_stack([1.35 + 0.62 * np.cos(ang + 0.3), 0.68 * np.sin(ang + 0.3)])
    pts = np.vstack([c1, c2])
    n = len(pts)
    A = np.zeros((n, n))
    for i in range(6):
        for j in range(i + 1, 6):
            if (j - i) in (1, 2, 5):
                A[i, j] = A[j, i] = 1
        for j in range(6 + i + 1, 12):
            pass
    for i in range(6, 12):
        for j in range(i + 1, 12):
            if (j - i) in (1, 2, 5):
                A[i, j] = A[j, i] = 1
    # Sparse bridge edges across communities
    for u, v in [(0, 9), (1, 8)]:
        A[u, v] = A[v, u] = 1

    D = np.diag(A.sum(axis=1))
    L = D - A
    vals, vecs = np.linalg.eigh(L)
    fiedler = vecs[:, 1]

    for i in range(n):
        for j in range(i + 1, n):
            if A[i, j] > 0:
                cross = (fiedler[i] * fiedler[j]) < 0
                ax.plot([pts[i, 0], pts[j, 0]], [pts[i, 1], pts[j, 1]],
                        color=RED if cross else "#9aa5b8",
                        lw=1.9 if cross else 1.2,
                        ls="--" if cross else "-", zorder=1)
    ax.axvline(0, color=RED, lw=1.1, ls=":", alpha=0.7)
    ax.scatter(pts[:6, 0], pts[:6, 1], s=110, color=BLUE, edgecolor="#fff", lw=1.2, zorder=3, label=r"$v_2 < 0$")
    ax.scatter(pts[6:, 0], pts[6:, 1], s=110, color=GREEN, edgecolor="#fff", lw=1.2, zorder=3, label=r"$v_2 > 0$")
    ax.text(0.05, 0.86, "Min Spectral Cut", color=RED, fontsize=8.5, fontweight="bold")
    ax.set_title("13A. Fiedler Vector Spectral Partition")
    ax.set_xlim(-2.3, 2.3)
    ax.set_ylim(-1.05, 1.08)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.legend(loc="lower center", ncol=2, frameon=True, fontsize=8)

    # 13B: Graph Laplacian spectrum
    ax = axes[1]
    idx = np.arange(1, n + 1)
    colors = [SLATE, RED] + [BLUE] * (n - 2)
    ax.bar(idx, vals, color=colors, width=0.62, edgecolor="#1f2937", lw=0.5, alpha=0.88)
    ax.annotate(r"$\lambda_2 = %.2f$ (Fiedler)" % vals[1],
                xy=(2, vals[1] + 0.08), xytext=(2.1, 5.15),
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.3),
                fontsize=8.5, color=RED, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.22", fc="#ffffff", ec=RED, lw=0.6, alpha=0.95))
    ax.set_title(r"13B. Laplacian Spectrum $L = D - A$")
    ax.set_xlabel("Eigenvalue Index $k$")
    ax.set_ylabel(r"$\lambda_k(L)$")
    ax.set_xticks(idx)
    ax.grid(True, axis="y")

    # 13C: s-t Flow Network & Min-Cut
    ax = axes[2]
    pos = {
        "s": (0.12, 0.50),
        "A": (0.42, 0.80),
        "B": (0.42, 0.20),
        "C": (0.72, 0.80),
        "D": (0.72, 0.20),
        "t": (0.94, 0.50),
    }
    edges = [
        ("s", "A", "10/10", False), ("s", "B", "9/10", False),
        ("A", "C", "8/8", True), ("A", "D", "2/4", True),
        ("B", "D", "9/9", True), ("C", "t", "8/10", False),
        ("D", "t", "11/12", False),
    ]
    for u, v, lbl, is_cut in edges:
        x0, y0 = pos[u]
        x1, y1 = pos[v]
        arr = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                              mutation_scale=12, shrinkA=14, shrinkB=14,
                              color=RED if is_cut else BLUE,
                              lw=2.0 if is_cut else 1.4)
        ax.add_patch(arr)
        mx, my = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
        off_y = 0.07 if y1 >= y0 else -0.09
        if u == "A" and v == "D":
            mx, my, off_y = 0.52, 0.56, 0.0
        ax.text(mx, my + off_y, lbl, fontsize=8, ha="center", va="center",
                color=RED if is_cut else "#1f2937",
                bbox=dict(boxstyle="round,pad=0.14", fc="#fff", ec="none", alpha=0.85))
    ax.plot([0.57, 0.57], [0.05, 0.95], color=RED, ls="--", lw=1.4)
    ax.text(0.585, 0.92, "Min Cut = 19", color=RED, fontsize=8, fontweight="bold")
    for k, (x, y) in pos.items():
        fc = GREEN if k in ("s", "t") else "#eef2f8"
        tc = "#fff" if k in ("s", "t") else "#14161c"
        ax.scatter([x], [y], s=260, color=fc, edgecolor="#14161c", lw=1.2, zorder=4)
        ax.text(x, y, k, ha="center", va="center", color=tc, fontweight="bold", fontsize=9, zorder=5)
    ax.set_xlim(0.0, 1.04)
    ax.set_ylim(0.0, 1.04)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title("13C. Max-Flow = Min-Cut Theorem")

    fig.savefig(os.path.join(OUT, "fig-13-ch25.png"), dpi=180)
    plt.close(fig)


def make_fig14():
    fig, axes = plt.subplots(1, 3, figsize=(14.0, 3.25), dpi=180)
    fig.subplots_adjust(left=0.05, right=0.985, top=0.86, bottom=0.18, wspace=0.28)

    # 14A: Semicircular Cauchy contour in C
    ax = axes[0]
    th = np.linspace(0, np.pi, 200)
    R = 2.8
    ax.plot(R * np.cos(th), R * np.sin(th), color=BLUE, lw=2.2, label=r"Arc $\Gamma_R$")
    ax.plot([-R, R], [0, 0], color=BLUE, lw=2.2)
    ax.fill(np.concatenate([R * np.cos(th), [-R]]), np.concatenate([R * np.sin(th), [0]]),
            color=BLUE, alpha=0.07)
    ax.axhline(0, color=SLATE, lw=0.8)
    ax.axvline(0, color=SLATE, lw=0.8)
    # Poles
    ax.scatter([0, 0], [1.0, 2.0], marker="x", s=70, color=RED, lw=2.2, zorder=5)
    ax.scatter([0, 0], [-1.0, -2.0], marker="x", s=55, color=SLATE, lw=1.6, alpha=0.55)
    ax.text(0.18, 1.0, r"$z_1 = i$ (inside)", color=RED, fontsize=8.5, va="center")
    ax.text(0.18, 2.0, r"$z_2 = 2i$ (inside)", color=RED, fontsize=8.5, va="center")
    ax.annotate("", xy=(-0.4, R * 0.99), xytext=(0.4, R * 0.99),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=2))
    ax.annotate("", xy=(1.2, 0), xytext=(0.2, 0),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=2))
    ax.set_xlim(-3.3, 3.3)
    ax.set_ylim(-2.4, 3.3)
    ax.set_xlabel(r"$\mathrm{Re}(z)$")
    ax.set_ylabel(r"$\mathrm{Im}(z)$")
    ax.set_title("14A. Upper-Half Residue Contour")
    ax.grid(True)

    # 14B: |f(z)| contour landscape for 1/(z^2+1)
    ax = axes[1]
    x = np.linspace(-2.2, 2.2, 180)
    y = np.linspace(-2.2, 2.2, 180)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y
    M = np.minimum(np.abs(1.0 / (Z ** 2 + 1.0 + 1e-9)), 4.5)
    cs = ax.contourf(X, Y, M, levels=16, cmap="RdYlBu_r")
    ax.contour(X, Y, M, levels=[0.4, 0.8, 1.4, 2.4, 3.8], colors="#14161c", linewidths=0.55, alpha=0.55)
    ax.scatter([0, 0], [1, -1], color="#fff", edgecolor="#14161c", s=38, zorder=5)
    ax.set_title(r"14B. Modulus $|1/(z^2+1)|$ Near Poles $\pm i$")
    ax.set_xlabel(r"$\mathrm{Re}(z)$")
    ax.set_ylabel(r"$\mathrm{Im}(z)$")

    # 14C: Conformal Joukowsky map w = z + 1/z
    ax = axes[2]
    phi = np.linspace(0, 2 * np.pi, 400)
    c = -0.14 + 0.12j
    r = np.abs(1.0 - c)
    zc = c + r * np.exp(1j * phi)
    wc = zc + 1.0 / zc
    # Also draw concentric streamlines
    for dr in [0.18, 0.36]:
        z2 = c + (r + dr) * np.exp(1j * phi)
        w2 = z2 + 1.0 / z2
        ax.plot(w2.real, w2.imag, color=BLUE, lw=0.85, alpha=0.45)
    ax.plot(zc.real, zc.imag, color=SLATE, ls="--", lw=1.1, label="Offset circle $z$")
    ax.fill(wc.real, wc.imag, color=RED, alpha=0.14)
    ax.plot(wc.real, wc.imag, color=RED, lw=2.1, label=r"Airfoil $w = z + 1/z$")
    ax.axhline(0, color=SLATE, lw=0.7)
    ax.axvline(0, color=SLATE, lw=0.7)
    ax.set_aspect("equal", "box")
    ax.set_xlim(-2.9, 2.9)
    ax.set_ylim(-1.6, 1.8)
    ax.set_xlabel(r"$\mathrm{Re}(w)$")
    ax.set_ylabel(r"$\mathrm{Im}(w)$")
    ax.set_title("14C. Conformal Joukowsky Map")
    ax.legend(loc="upper right", fontsize=7.5, frameon=True)
    ax.grid(True)

    fig.savefig(os.path.join(OUT, "fig-14-ch27.png"), dpi=180)
    plt.close(fig)


def make_fig15():
    fig, axes = plt.subplots(1, 3, figsize=(14.0, 3.25), dpi=180)
    fig.subplots_adjust(left=0.04, right=0.985, top=0.86, bottom=0.17, wspace=0.26)

    # 15A: Spherical Geodesic Triangle (K > 0, sum of angles = 270 deg)
    ax = axes[0]
    t = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(t), np.sin(t), color=SLATE, lw=1.4)
    # Equator ellipse
    ax.plot(np.cos(t), 0.28 * np.sin(t), color="#b5bdc9", lw=0.9, ls="--")
    # Three geodesic arcs forming an octant triangle (90 + 90 + 90 = 270 deg)
    s1 = np.linspace(0, np.pi / 2, 100)
    # North pole (0,1) to (0.85, -0.15) and (-0.75, -0.19)
    ax.plot(0.0 * np.cos(s1), np.sin(s1), color=BLUE, lw=0.0)
    arc1_x = 0.78 * np.sin(s1)
    arc1_y = np.cos(s1) - 0.16 * np.sin(s1)
    arc2_x = -0.66 * np.sin(s1)
    arc2_y = np.cos(s1) - 0.21 * np.sin(s1)
    eq_t = np.linspace(np.arccos(-0.66), np.arccos(0.78), 100)
    arc3_x = np.cos(eq_t)
    arc3_y = -0.28 * np.sin(eq_t)
    # Fill octant
    px = np.concatenate([arc1_x, arc3_x[::-1], arc2_x[::-1]])
    py = np.concatenate([arc1_y, arc3_y[::-1], arc2_y[::-1]])
    ax.fill(px, py, color=RED, alpha=0.14)
    ax.plot(arc1_x, arc1_y, color=RED, lw=2.2)
    ax.plot(arc2_x, arc2_y, color=RED, lw=2.2)
    ax.plot(arc3_x, arc3_y, color=RED, lw=2.2)
    ax.scatter([0, arc1_x[-1], arc2_x[-1]], [1, arc1_y[-1], arc2_y[-1]], color=BLUE, s=42, zorder=5)
    ax.text(0.0, 0.30, r"$\Sigma\theta_i = \frac{3\pi}{2} > \pi$", ha="center", fontsize=9, color=RED, fontweight="bold")
    ax.text(0.0, -0.66, r"Gauss-Bonnet: $\iint K\,dA = \frac{\pi}{2}$", ha="center", fontsize=8.2, color="#1f2937",
            bbox=dict(boxstyle="round,pad=0.18", fc="#ffffff", ec="none", alpha=0.88))
    ax.set_aspect("equal", "box")
    ax.set_xlim(-1.18, 1.18)
    ax.set_ylim(-1.12, 1.14)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(r"15A. Spherical Geodesic Triangle ($K>0$)")

    # 15B: Saddle Surface / Negative Gaussian Curvature (K < 0)
    ax = axes[1]
    u = np.linspace(-1.4, 1.4, 150)
    v = np.linspace(-1.4, 1.4, 150)
    U, V = np.meshgrid(u, v)
    Z = U ** 2 - V ** 2
    K = -4.0 / (1.0 + 4.0 * (U ** 2 + V ** 2)) ** 2
    ax.contourf(U, V, K, levels=16, cmap="coolwarm")
    ax.contour(U, V, Z, levels=np.linspace(-1.6, 1.6, 11), colors="#14161c", linewidths=0.75, alpha=0.65)
    ax.scatter([0], [0], color="#fff", edgecolor="#14161c", s=42, zorder=5)
    ax.text(0.08, 0.14, r"$K(0,0)=-4$", fontsize=8.5, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.18", fc="#fff", ec="none", alpha=0.85))
    ax.set_xlabel("$u$")
    ax.set_ylabel("$v$")
    ax.set_title(r"15B. Hyperbolic Saddle ($z=u^2-v^2,\, K<0$)")

    # 15C: Lie Group SO(2) and Tangent Algebra so(2)
    ax = axes[2]
    ax.plot(np.cos(t), np.sin(t), color=BLUE, lw=2.2, label=r"Lie Group $SO(2)$")
    # Tangent line at identity I = (1, 0)
    ax.plot([1, 1], [-1.1, 1.25], color=RED, lw=1.6, ls="--", label=r"Lie Algebra $\mathfrak{so}(2) = T_I SO(2)$")
    ax.annotate("", xy=(1.0, 0.92), xytext=(1.0, 0.0),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.2))
    # Exponential map arrow curving onto circle
    th_exp = np.linspace(0, 0.92, 60)
    ax.plot(np.cos(th_exp), np.sin(th_exp), color=GREEN, lw=3.0)
    ax.annotate("", xy=(np.cos(0.92), np.sin(0.92)), xytext=(1.0, 0.92),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5, ls=":", connectionstyle="arc3,rad=0.22"))
    ax.scatter([1, np.cos(0.92)], [0, np.sin(0.92)], color=[BLUE, GREEN], s=48, zorder=5)
    ax.text(1.07, 0.0, r"$I$", fontsize=9.5, va="center", fontweight="bold")
    ax.text(1.07, 0.50, r"$\theta J$", fontsize=9, color=RED, fontweight="bold")
    ax.text(0.08, 1.07, r"$\exp(\theta J)$", fontsize=9, color=GREEN, fontweight="bold")
    ax.set_aspect("equal", "box")
    ax.set_xlim(-1.25, 1.55)
    ax.set_ylim(-1.18, 1.28)
    ax.axhline(0, color="#d1d5db", lw=0.7)
    ax.axvline(0, color="#d1d5db", lw=0.7)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.legend(loc="lower left", fontsize=7.5, frameon=True)
    ax.set_title(r"15C. Exponential Map $\exp:\mathfrak{g}\to G$")

    fig.savefig(os.path.join(OUT, "fig-15-ch28.png"), dpi=180)
    plt.close(fig)


def make_fig16():
    fig, axes = plt.subplots(1, 3, figsize=(14.0, 3.25), dpi=180)
    fig.subplots_adjust(left=0.045, right=0.985, top=0.86, bottom=0.18, wspace=0.28)
    rng = np.random.default_rng(42)

    # 16A: GARCH(1,1) volatility clustering
    ax = axes[0]
    T = 260
    omega, alpha, beta = 0.05, 0.14, 0.82
    r = np.zeros(T)
    sig2 = np.zeros(T)
    sig2[0] = omega / (1 - alpha - beta)
    z = rng.standard_normal(T)
    z[95] = -3.8
    z[180] = 3.4
    for t in range(1, T):
        sig2[t] = omega + alpha * r[t - 1] ** 2 + beta * sig2[t - 1]
        r[t] = np.sqrt(sig2[t]) * z[t]
    sig = np.sqrt(sig2)
    xs = np.arange(T)
    ax.plot(xs, r, color=SLATE, lw=0.75, alpha=0.8, label=r"Returns $r_t$")
    ax.plot(xs, 2 * sig, color=RED, lw=1.45, label=r"$\pm 2\sigma_t$ GARCH(1,1)")
    ax.plot(xs, -2 * sig, color=RED, lw=1.45)
    ax.fill_between(xs, -2 * sig, 2 * sig, color=RED, alpha=0.09)
    ax.set_title("16A. GARCH(1,1) Volatility Clustering")
    ax.set_xlabel("Trading Day $t$")
    ax.set_ylabel("Return (%)")
    ax.legend(loc="upper left", fontsize=7.5, frameon=True)
    ax.grid(True)

    # 16B: ACF comparison: Stationary AR(1) vs Unit Root I(1)
    ax = axes[1]
    lags = np.arange(1, 16)
    acf_ar = 0.78 ** lags
    acf_rw = np.maximum(0.52, 1.0 - 0.025 * lags)
    w = 0.36
    ax.bar(lags - w / 2, acf_ar, width=w, color=BLUE, alpha=0.88, label=r"Stationary AR(1) $\phi=0.78$")
    ax.bar(lags + w / 2, acf_rw, width=w, color=GOLD, alpha=0.85, label=r"Unit Root $I(1)$ Random Walk")
    ax.axhline(1.96 / np.sqrt(250), color=RED, ls="--", lw=0.95, label="95% White-Noise Bound")
    ax.set_title("16B. ACF Decay: Stationary vs. Unit Root")
    ax.set_xlabel("Lag $h$")
    ax.set_ylabel(r"Autocorrelation $\rho(h)$")
    ax.set_ylim(0, 1.12)
    ax.legend(loc="upper right", fontsize=7.2, frameon=True)
    ax.grid(True, axis="y")

    # 16C: 1D Kalman Filter tracking latent state
    ax = axes[2]
    N = 80
    ts = np.arange(N)
    x_true = np.cumsum(0.28 * rng.standard_normal(N)) + 0.08 * ts
    y_obs = x_true + 1.15 * rng.standard_normal(N)
    x_hat = np.zeros(N)
    P = np.zeros(N)
    Q, R = 0.10, 1.32
    x_hat[0], P[0] = y_obs[0], 1.5
    for k in range(1, N):
        x_pred = x_hat[k - 1] + 0.08
        P_pred = P[k - 1] + Q
        K = P_pred / (P_pred + R)
        x_hat[k] = x_pred + K * (y_obs[k] - x_pred)
        P[k] = (1 - K) * P_pred
    std = np.sqrt(P)
    ax.scatter(ts, y_obs, s=11, color=SLATE, alpha=0.42, label=r"Noisy obs $y_t$")
    ax.plot(ts, x_true, color=BLUE, lw=1.4, ls="--", label=r"True state $x_t$")
    ax.plot(ts, x_hat, color=GREEN, lw=2.0, label=r"Kalman $\hat{x}_{t|t}$")
    ax.fill_between(ts, x_hat - 2 * std, x_hat + 2 * std, color=GREEN, alpha=0.14)
    ax.set_title("16C. Recursive Kalman State Filtering")
    ax.set_xlabel("Step $t$")
    ax.set_ylabel("State Value")
    ax.legend(loc="upper left", fontsize=7.5, frameon=True)
    ax.grid(True)

    fig.savefig(os.path.join(OUT, "fig-16-ch30.png"), dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    make_fig13()
    make_fig14()
    make_fig15()
    make_fig16()
    print("Generated Figures 13-16 in", OUT)
