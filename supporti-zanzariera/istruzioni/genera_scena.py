"""Esporta le mesh dei pezzi in scena.js, usato da pagina.html per disegnare i passaggi."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import cadquery as cq
import supporto_zanzariera as s

Z0, Z1 = -24.0, 64.0
rete = cq.Workplane("XY").box(14, 0.6, Z1 - Z0, centered=False).translate((s.GIOCO + s.TELAIO_L - 3, 4.7, Z0))
muro = cq.Workplane("XY").box(22, 96, Z1 - Z0, centered=False).translate((-22, -44, Z0))
muro = muro.cut(cq.Workplane("YZ").workplane(offset=-22).center(s.Y_MURO, s.ZC).circle(3.0).extrude(22))
oggetti = {
    "muro": (muro, "#d9c7a8", 1),
    "tassello": (s.tassello().translate((0.5, 0, 0)), "#c94f4f", 1),
    "base": (s.base(), "#3b78b5", 1),
    "dado": (s.dado(), "#9aa0a6", 1),
    "vitemuro": (s.vite_muro(), "#9aa0a6", 1),
    "telaio": (s.telaio(Z0, Z1), "#f2f2f2", 1),
    "rete": (rete, "#6b7780", 0.16),
    "fermo": (s.fermo(), "#e8902a", 1),
    "pomello": (s.pomello_montato(), "#3a3a3a", 1),
    "vite": (s.vite_pomello(), "#9aa0a6", 1),
}
dati = {}
for nome, (wp, colore, alpha) in oggetti.items():
    v, f = wp.val().tessellate(0.03, 0.15)
    pos = []
    for t in f:
        for i in t:
            pos += [round(v[i].x, 3), round(v[i].y, 3), round(v[i].z, 3)]
    dati[nome] = {"pos": pos, "colore": colore, "alpha": alpha}
quote = {k: getattr(s, k) for k in ("GIOCO", "TELAIO_L", "TELAIO_SP", "ZC", "Y_MURO", "Y_POMELLO", "LINGUA_X",
                                    "X_POMELLO", "BASE_PROF", "LINGUA_SPORG", "BASE_X", "FERMO_SP", "POMELLO_H")}
Path(__file__).with_name("scena.js").write_text(
    "window.SCENA=" + json.dumps(dati) + ";\nwindow.QUOTE=" + json.dumps(quote) + ";\n")
print("scena.js scritto,", sum(len(d["pos"]) for d in dati.values()) // 9, "triangoli")
