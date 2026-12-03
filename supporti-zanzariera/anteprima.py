"""Genera export/anteprima.png: assieme montato e pezzi singoli."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import supporto_zanzariera as s


def tri(wp):
    v, f = wp.val().tessellate(0.05, 0.2)
    v = np.array([[p.x, p.y, p.z] for p in v])
    return v[np.array(f)]


def disegna(ax, pezzi, elev, azim, titolo):
    luce = np.array([0.4, -0.6, 0.7]); luce /= np.linalg.norm(luce)
    tutti = []
    for wp, colore, alpha in pezzi:
        t = tri(wp); tutti.append(t.reshape(-1, 3))
        n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
        n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-12
        k = 0.45 + 0.55 * np.abs(n @ luce)
        col = np.clip(np.outer(k, colore), 0, 1)
        ax.add_collection3d(Poly3DCollection(t, facecolors=np.c_[col, np.full(len(col), alpha)], edgecolors="none"))
    p = np.vstack(tutti); c = (p.max(0) + p.min(0)) / 2; r = (p.max(0) - p.min(0)).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r); ax.set_ylim(c[1] - r, c[1] + r); ax.set_zlim(c[2] - r, c[2] + r)
    ax.set_box_aspect((1, 1, 1)); ax.view_init(elev, azim); ax.set_axis_off(); ax.set_title(titolo, fontsize=11)


B, P, K, T = (0.20, 0.45, 0.70), (0.90, 0.55, 0.15), (0.3, 0.3, 0.3), (0.8, 0.8, 0.8)
fig = plt.figure(figsize=(15, 10), dpi=110)
ass = [(s.base(), B, 1), (s.piastrina(), P, 1), (s.pomello_montato(), K, 1), (s.telaio_di_prova(), T, 0.55)]
disegna(fig.add_subplot(2, 3, 1, projection="3d"), ass, 22, 55, "Assieme, vista dall'esterno")
disegna(fig.add_subplot(2, 3, 2, projection="3d"), ass, 88, -90, "Assieme dall'alto (muro a sinistra)")
disegna(fig.add_subplot(2, 3, 3, projection="3d"), [(s.base(), B, 1)], 20, 40, "Base, lato vite a muro")
disegna(fig.add_subplot(2, 3, 4, projection="3d"), [(s.base(), B, 1)], 15, 215, "Base, lato muro (sede dado)")
disegna(fig.add_subplot(2, 3, 5, projection="3d"), [(s.piastrina(), P, 1)], 20, 215, "Piastrina con gambe")
disegna(fig.add_subplot(2, 3, 6, projection="3d"), [(s.pomello(), K, 1)], 40, 30, "Pomello")
fig.tight_layout()
out = Path(__file__).parent / "export" / "anteprima.png"
fig.savefig(out); print(out)
