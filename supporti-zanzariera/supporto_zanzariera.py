"""
Supporto smontabile per zanzariera a telaio fisso (profilo Sangiorgio Linea B)
montata in luce nel vano murale, lato esterno.

Tre pezzi stampati per ogni punto di fissaggio:
  base      si avvita alla spalletta, dietro il telaio, e fa da battuta
  piastrina va davanti al telaio, due gambe entrano nel gioco telaio/muro
  pomello   riceve la testa esagonale della vite M4

Uso:
    pip install cadquery
    python supporto_zanzariera.py

Riferimento assi (pezzi in posizione di montaggio):
    X  distanza dalla spalletta (X=0 e' l'intonaco)
    Y  profondita': Y=0 faccia posteriore del telaio, Y positivo verso l'esterno
    Z  verticale
"""

import math
from pathlib import Path

import cadquery as cq

# ---------------------------------------------------------------- parametri
# Profilo (misurato: 26 x 10 mm, faccia da 26 verso l'esterno)
TELAIO_L = 26.0          # larghezza faccia a vista
TELAIO_SP = 10.0         # spessore (profondita')

# Montaggio
GIOCO = 6.0              # gioco tra telaio e spalletta, per lato
TOLL = 0.3               # tolleranza di stampa sugli accoppiamenti

# Vite del pomello (M4 testa esagonale) e dado
VITE_D = 4.0
VITE_FORO = 4.5
DADO_CHIAVE = 7.0        # M4: chiave 7
DADO_H = 3.2
TESTA_CHIAVE = 7.0
TESTA_H = 2.8

# Vite a muro (tassello da 6, vite 4-4,5 mm a testa bombata + rondella)
MURO_FORO = 5.0
MURO_SEDE = 11.0         # larghezza sede testa/rondella
MURO_ASOLA = 5.0         # corsa di regolazione in profondita'
MURO_FONDO = 6.0         # materiale sotto la testa

# Base
BASE_PRESA = 14.0        # quanto la battuta copre la faccia del telaio
BASE_PROF = 24.0         # ingombro in profondita' (Y)
BASE_H = 40.0            # altezza (Z)
Z_POMELLO = 10.0         # quota vite pomello
Z_MURO = 28.0            # quota vite a muro
DADO_DIST = 4.5          # materiale tra battuta e dado

# Piastrina
PIASTRA_SP = 4.0
PIASTRA_H = 20.0
PIASTRA_PRESA = 12.0     # quanto preme sulla faccia a vista del telaio

# Pomello
POMELLO_D = 20.0
POMELLO_H = 7.0
POMELLO_LOBI = 6

# ---------------------------------------------------------------- derivati
BASE_X = GIOCO + BASE_PRESA
# asse vite pomello: dado con un piatto a filo muro
X_VITE = DADO_CHIAVE / 2 + TOLL / 2 + 0.1
GIOCO_MIN = X_VITE + VITE_D / 2 + 0.2

assert GIOCO >= GIOCO_MIN, (
    f"Gioco {GIOCO} mm troppo piccolo per questa vite: minimo {GIOCO_MIN:.1f} mm. "
    "Aumenta GIOCO oppure passa a M3 (VITE_D=3, VITE_FORO=3.4, DADO_CHIAVE=5.5, DADO_H=2.4)."
)


def _esagono_piatti_x(chiave: float):
    """Vertici di un esagono con due piatti perpendicolari all'asse X locale."""
    r = chiave / 2 / math.cos(math.radians(30))
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(30, 390, 60)]


def base() -> cq.Workplane:
    """Blocchetto a muro con battuta, sede dado e asola per la vite a muro."""
    b = cq.Workplane("XY").box(BASE_X, BASE_PROF, BASE_H, centered=False).translate(
        (0, -BASE_PROF, 0)
    )

    # foro vite pomello, lungo Y
    foro = (
        cq.Workplane("XZ")
        .center(X_VITE, Z_POMELLO)
        .circle(VITE_FORO / 2)
        .extrude(BASE_PROF - 2)          # XZ estrude verso -Y
    )
    b = b.cut(foro)

    # sede dado, aperta sulla faccia a muro (il dado si infila prima di montare)
    ch = DADO_CHIAVE + TOLL
    sede = (
        cq.Workplane("XZ")
        .center(X_VITE, Z_POMELLO)
        .polyline(_esagono_piatti_x(ch)).close()   # un piatto parallelo al muro
        .extrude(DADO_H + TOLL)
    )
    imbocco = (
        cq.Workplane("XZ")
        .center(X_VITE / 2 - 0.5, Z_POMELLO)
        .rect(X_VITE + 1, ch / 0.866025)
        .extrude(DADO_H + TOLL)
    )
    b = b.cut(sede.union(imbocco).translate((0, -DADO_DIST, 0)))

    # asola vite a muro (lungo X, regolabile in Y)
    y_c = -BASE_PROF / 2 - 1
    asola = (
        cq.Workplane("YZ")
        .center(y_c, Z_MURO)
        .slot2D(MURO_FORO + MURO_ASOLA, MURO_FORO, 0)
        .extrude(BASE_X)
    )
    sede_testa = (
        cq.Workplane("YZ")
        .workplane(offset=MURO_FONDO)
        .center(y_c, Z_MURO)
        .slot2D(MURO_SEDE + MURO_ASOLA, MURO_SEDE, 0)
        .extrude(BASE_X - MURO_FONDO)
    )
    b = b.cut(asola).cut(sede_testa)

    # smussi sugli spigoli verticali lontani dal muro
    b = b.edges("|Z and >X").chamfer(1.0)
    return b


def piastrina() -> cq.Workplane:
    """Piastrina frontale con due gambe che entrano nel gioco e toccano la base."""
    x0 = 0.4
    larg = GIOCO + PIASTRA_PRESA - x0
    p = (
        cq.Workplane("XY")
        .box(larg, PIASTRA_SP, PIASTRA_H, centered=False)
        .translate((x0, TELAIO_SP, 0))
    )
    # gambe: poco piu' corte dello spessore del telaio, cosi' il serraggio preme sul profilo
    gamba_l = TELAIO_SP - 0.4
    gamba_x = GIOCO - x0 - TOLL
    gamba_z = PIASTRA_H / 2 - VITE_FORO / 2 - 1.5
    for z in (0, PIASTRA_H - gamba_z):
        g = (
            cq.Workplane("XY")
            .box(gamba_x, gamba_l, gamba_z, centered=False)
            .translate((x0, TELAIO_SP - gamba_l, z))
        )
        p = p.union(g)
    foro = (
        cq.Workplane("XZ")
        .workplane(offset=-(TELAIO_SP + PIASTRA_SP))
        .center(X_VITE, PIASTRA_H / 2)
        .circle(VITE_FORO / 2)
        .extrude(PIASTRA_SP)
    )
    p = p.cut(foro)
    return p.translate((0, 0, Z_POMELLO - PIASTRA_H / 2))


def pomello() -> cq.Workplane:
    """Pomello a lobi con sede per la testa esagonale M4. Modellato con asse Z."""
    k = cq.Workplane("XY").circle(POMELLO_D / 2).extrude(POMELLO_H)
    tacche = (
        cq.Workplane("XY")
        .polarArray(POMELLO_D / 2 + 1.2, 0, 360, POMELLO_LOBI)
        .circle(3.2)
        .extrude(POMELLO_H)
    )
    k = k.cut(tacche)
    k = k.faces(">Z").edges().chamfer(0.8)
    k = k.cut(cq.Workplane("XY").circle(VITE_FORO / 2).extrude(POMELLO_H))
    sede = (
        cq.Workplane("XY")
        .workplane(offset=POMELLO_H - (TESTA_H + 0.4))
        .polygon(6, (TESTA_CHIAVE + 0.2) / 0.866025)
        .extrude(TESTA_H + 0.4)
    )
    return k.cut(sede)


def telaio_di_prova(lunghezza: float = 60.0) -> cq.Workplane:
    """Spezzone di profilo, solo per i controlli e l'anteprima."""
    return (
        cq.Workplane("XY")
        .box(TELAIO_L, TELAIO_SP, lunghezza, centered=False)
        .translate((GIOCO, 0, Z_POMELLO - lunghezza / 2 + 8))
    )


def vite_di_prova(lunghezza: float = 30.0) -> cq.Workplane:
    """Gambo della vite M4, solo per i controlli."""
    y_testa = TELAIO_SP + PIASTRA_SP + (POMELLO_H - TESTA_H - 0.4)
    return (
        cq.Workplane("XZ")
        .workplane(offset=-y_testa)
        .center(X_VITE, Z_POMELLO)
        .circle(VITE_D / 2)
        .extrude(lunghezza)
    )


def pomello_montato() -> cq.Workplane:
    k = pomello().rotate((0, 0, 0), (1, 0, 0), -90)   # asse Z -> asse Y, testa verso l'esterno
    return k.translate((X_VITE, TELAIO_SP + PIASTRA_SP, Z_POMELLO))


def volume_comune(a: cq.Workplane, b: cq.Workplane) -> float:
    try:
        return a.intersect(b).val().Volume()
    except Exception:
        return 0.0


def main() -> None:
    out = Path(__file__).parent / "export"
    out.mkdir(exist_ok=True)

    pezzi = {"base": base(), "piastrina": piastrina(), "pomello": pomello()}
    for nome, pezzo in pezzi.items():
        cq.exporters.export(pezzo, str(out / f"{nome}.stl"), tolerance=0.02, angularTolerance=0.1)
        cq.exporters.export(pezzo, str(out / f"{nome}.step"))
        bb = pezzo.val().BoundingBox()
        print(f"{nome:10s} {bb.xlen:5.1f} x {bb.ylen:5.1f} x {bb.zlen:5.1f} mm   "
              f"volume {pezzo.val().Volume() / 1000:5.2f} cm3")

    # controlli di interferenza in posizione di montaggio
    telaio, vite = telaio_di_prova(), vite_di_prova()
    controlli = {
        "base / telaio": volume_comune(pezzi["base"], telaio),
        "piastrina / telaio": volume_comune(pezzi["piastrina"], telaio),
        "piastrina / base": volume_comune(pezzi["piastrina"], pezzi["base"]),
        "vite / telaio": volume_comune(vite, telaio),
        "vite / base": volume_comune(vite, pezzi["base"]),
        "vite / piastrina": volume_comune(vite, pezzi["piastrina"]),
        "pomello / piastrina": volume_comune(pomello_montato(), pezzi["piastrina"]),
    }
    print("\nInterferenze (mm3, devono essere 0):")
    for nome, v in controlli.items():
        print(f"  {nome:22s} {v:8.3f}  {'OK' if v < 1e-3 else 'INTERFERENZA'}")

    y_testa = TELAIO_SP + PIASTRA_SP + (POMELLO_H - TESTA_H - 0.4)
    y_dado = DADO_DIST + DADO_H + TOLL
    print(f"\nGioco minimo ammesso con questa vite: {GIOCO_MIN:.1f} mm (impostato {GIOCO})")
    print(f"Lunghezza vite: minimo {y_testa + y_dado:.1f} mm sotto testa, "
          f"massimo {y_testa + BASE_PROF - 2:.1f} mm")

    assieme = (
        cq.Assembly()
        .add(pezzi["base"], name="base", color=cq.Color(0.20, 0.45, 0.70))
        .add(pezzi["piastrina"], name="piastrina", color=cq.Color(0.90, 0.55, 0.15))
        .add(pomello_montato(), name="pomello", color=cq.Color(0.25, 0.25, 0.25))
        .add(telaio, name="telaio", color=cq.Color(0.85, 0.85, 0.85))
    )
    assieme.export(str(out / "assieme.step"))


if __name__ == "__main__":
    main()
