"""
Supporto smontabile per zanzariera a telaio fisso (profilo Sangiorgio Linea B)
montata in luce nel vano murale, lato esterno.

Tre pezzi stampati per ogni punto di fissaggio:
  base    si avvita alla spalletta dietro il telaio e fa da battuta; una lingua
          passa nel gioco telaio/muro e sporge davanti al telaio
  fermo   blocchetto che si appoggia alla lingua, davanti al telaio
  pomello stringe il fermo sulla lingua; il suo asse e' perpendicolare al muro,
          quindi gira libero dentro il vano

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

# Vite del pomello (M4 x 20 testa esagonale) e dado
VITE_D = 4.0
VITE_L = 20.0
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
BASE_PROF = 22.0         # ingombro in profondita' dietro il telaio (Y)
BASE_H = 40.0            # altezza (Z)

# Lingua (parte della base che passa nel gioco e sporge davanti al telaio)
LINGUA_H = 24.0
LINGUA_SPORG = 24.0      # sporgenza davanti alla faccia a vista del telaio
POMELLO_DIST = 12.0      # asse pomello dalla faccia a vista del telaio

# Fermo
FERMO_H = 30.0
FERMO_ASOLA = 4.0        # corsa del fermo verso il telaio
FERMO_LABBRO_X = 3.2     # quanto i labbri scendono ai lati della lingua

# Pomello
POMELLO_D = 20.0
POMELLO_H = 7.0
POMELLO_LOBI = 6

# ---------------------------------------------------------------- derivati
BASE_X = GIOCO + BASE_PRESA
ZC = BASE_H / 2                              # quota comune di vite a muro e pomello
Y_MURO = -BASE_PROF / 2 - 1                  # asse vite a muro
Y_POMELLO = TELAIO_SP + POMELLO_DIST         # asse pomello
LINGUA_X = GIOCO - TOLL                      # spessore della lingua
LINGUA_Y = TELAIO_SP + LINGUA_SPORG          # fin dove arriva la lingua
POMELLO_FONDO = POMELLO_H - (TESTA_H + 0.6)  # materiale sotto la testa della vite
# spessore del fermo calcolato perche' la vite arrivi a 0,3 mm dal muro
FERMO_SP = VITE_L + 0.3 - POMELLO_FONDO - LINGUA_X
GIOCO_MIN = DADO_H + TOLL + 2.0 + TOLL

assert GIOCO >= GIOCO_MIN, f"Gioco {GIOCO} mm troppo piccolo: minimo {GIOCO_MIN:.1f} mm."
assert FERMO_SP >= 6, "Fermo troppo sottile: usa una vite piu' lunga (VITE_L)."
assert POMELLO_DIST - POMELLO_D / 2 >= 1.5, "Il pomello toccherebbe il telaio."


def _esagono(chiave: float):
    r = chiave / 2 / math.cos(math.radians(30))
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(0, 360, 60)]


def base() -> cq.Workplane:
    """Blocchetto a muro con battuta, asola per la vite a muro e lingua con sede dado."""
    b = cq.Workplane("XY").box(BASE_X, BASE_PROF, BASE_H, centered=False).translate(
        (0, -BASE_PROF, 0)
    )
    b = b.edges("|Z and >X").chamfer(1.0)

    lingua = (
        cq.Workplane("XY")
        .box(LINGUA_X, LINGUA_Y, LINGUA_H, centered=False)
        .translate((0, 0, ZC - LINGUA_H / 2))
        .edges("|X and >Y")
        .chamfer(2.0)
    )
    b = b.union(lingua)

    # asola vite a muro (lungo X, regolabile in Y)
    asola = (
        cq.Workplane("YZ")
        .center(Y_MURO, ZC)
        .slot2D(MURO_FORO + MURO_ASOLA, MURO_FORO, 0)
        .extrude(BASE_X)
    )
    sede_testa = (
        cq.Workplane("YZ")
        .workplane(offset=MURO_FONDO)
        .center(Y_MURO, ZC)
        .slot2D(MURO_SEDE + MURO_ASOLA, MURO_SEDE, 0)
        .extrude(BASE_X - MURO_FONDO)
    )
    b = b.cut(asola).cut(sede_testa)

    # foro vite pomello e sede dado sulla faccia a muro della lingua
    foro = cq.Workplane("YZ").center(Y_POMELLO, ZC).circle(VITE_FORO / 2).extrude(LINGUA_X)
    sede_dado = (
        cq.Workplane("YZ")
        .center(Y_POMELLO, ZC)
        .polyline(_esagono(DADO_CHIAVE + TOLL))
        .close()
        .extrude(DADO_H + TOLL)
    )
    return b.cut(foro).cut(sede_dado)


def fermo(avanzamento: float = 0.0) -> cq.Workplane:
    """Blocchetto frontale. Scorre sulla lingua, guidato da due labbri, fino a toccare il telaio."""
    lung = LINGUA_SPORG                      # da Y=TELAIO_SP a Y=LINGUA_Y
    f = (
        cq.Workplane("XY")
        .box(FERMO_SP, lung, FERMO_H, centered=False)
        .translate((LINGUA_X, TELAIO_SP, ZC - FERMO_H / 2))
    )
    f = f.edges("|Z and >X").chamfer(1.0)

    labbro_z = (FERMO_H - LINGUA_H) / 2 - TOLL
    for z in (ZC - FERMO_H / 2, ZC + FERMO_H / 2 - labbro_z):
        labbro = (
            cq.Workplane("XY")
            .box(FERMO_LABBRO_X, lung - 0.5, labbro_z, centered=False)
            .translate((LINGUA_X - FERMO_LABBRO_X, TELAIO_SP + 0.5, z))
        )
        f = f.union(labbro)

    asola = (
        cq.Workplane("YZ")
        .workplane(offset=LINGUA_X)
        .center(Y_POMELLO, ZC)
        .slot2D(VITE_FORO + FERMO_ASOLA, VITE_FORO, 0)
        .extrude(FERMO_SP)
    )
    return f.cut(asola).translate((0, avanzamento, 0))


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
        .workplane(offset=POMELLO_FONDO)
        .polyline(_esagono(TESTA_CHIAVE + 0.2))
        .close()
        .extrude(POMELLO_H - POMELLO_FONDO)
    )
    return k.cut(sede)


# ------------------------------------------------- pezzi di contorno (controlli e disegni)
X_POMELLO = LINGUA_X + FERMO_SP              # faccia del fermo su cui appoggia il pomello


def pomello_montato() -> cq.Workplane:
    k = pomello().rotate((0, 0, 0), (0, 1, 0), 90)    # asse Z -> asse X
    return k.translate((X_POMELLO, Y_POMELLO, ZC))


def vite_pomello() -> cq.Workplane:
    x_testa = X_POMELLO + POMELLO_FONDO
    gambo = (
        cq.Workplane("YZ").workplane(offset=x_testa - VITE_L)
        .center(Y_POMELLO, ZC).circle(VITE_D / 2).extrude(VITE_L)
    )
    testa = (
        cq.Workplane("YZ").workplane(offset=x_testa)
        .center(Y_POMELLO, ZC).polyline(_esagono(TESTA_CHIAVE)).close().extrude(TESTA_H)
    )
    return gambo.union(testa)


def dado() -> cq.Workplane:
    return (
        cq.Workplane("YZ").workplane(offset=0.1)
        .center(Y_POMELLO, ZC).polyline(_esagono(DADO_CHIAVE)).close().extrude(DADO_H)
        .cut(cq.Workplane("YZ").center(Y_POMELLO, ZC).circle(VITE_D / 2).extrude(DADO_H + 1))
    )


def vite_muro(lunghezza: float = 40.0) -> cq.Workplane:
    rondella = (
        cq.Workplane("YZ").workplane(offset=MURO_FONDO).center(Y_MURO, ZC).circle(5.0).extrude(1.0)
    )
    testa = (
        cq.Workplane("YZ").workplane(offset=MURO_FONDO + 1).center(Y_MURO, ZC).circle(4.0).extrude(3.0)
        .faces(">X").edges().fillet(1.2)
    )
    gambo = (
        cq.Workplane("YZ").workplane(offset=MURO_FONDO + 1 - lunghezza)
        .center(Y_MURO, ZC).circle(2.2).extrude(lunghezza)
    )
    return rondella.union(testa).union(gambo)


def tassello() -> cq.Workplane:
    return cq.Workplane("YZ").workplane(offset=-30).center(Y_MURO, ZC).circle(3.0).extrude(30)


def telaio(z0: float = -35.0, z1: float = 75.0) -> cq.Workplane:
    return (
        cq.Workplane("XY").box(TELAIO_L, TELAIO_SP, z1 - z0, centered=False)
        .translate((GIOCO, 0, z0))
    )


def muro(z0: float = -35.0, z1: float = 75.0, forato: bool = True) -> cq.Workplane:
    """Spezzone di spalletta: l'intonaco e' la faccia X=0, la facciata e' la faccia a Y massimo."""
    m = cq.Workplane("XY").box(45, 150, z1 - z0, centered=False).translate((-45, -80, z0))
    if forato:
        m = m.cut(cq.Workplane("YZ").workplane(offset=-32).center(Y_MURO, ZC).circle(3.0).extrude(32))
    return m


def volume_comune(a: cq.Workplane, b: cq.Workplane) -> float:
    try:
        return a.intersect(b).val().Volume()
    except Exception:
        return 0.0


def main() -> None:
    out = Path(__file__).parent / "export"
    out.mkdir(exist_ok=True)

    pezzi = {"base": base(), "fermo": fermo(), "pomello": pomello()}
    for nome, pezzo in pezzi.items():
        cq.exporters.export(pezzo, str(out / f"{nome}.stl"), tolerance=0.02, angularTolerance=0.1)
        cq.exporters.export(pezzo, str(out / f"{nome}.step"))
        bb = pezzo.val().BoundingBox()
        print(f"{nome:8s} {bb.xlen:5.1f} x {bb.ylen:5.1f} x {bb.zlen:5.1f} mm   "
              f"volume {pezzo.val().Volume() / 1000:5.2f} cm3")

    # controlli di interferenza in posizione di montaggio, muro compreso
    tel, mur, vite, pom, dad, vm = telaio(), muro(forato=False), vite_pomello(), pomello_montato(), dado(), vite_muro()
    corsa = (                                   # volume spazzato dal telaio quando lo sfili verso l'esterno
        cq.Workplane("XY").box(TELAIO_L, 120, 110, centered=False).translate((GIOCO, 0, -35))
    )
    controlli = {
        "base / telaio": (pezzi["base"], tel),
        "base / muro": (pezzi["base"], mur),
        "base / corsa del telaio": (pezzi["base"], corsa),
        "fermo / telaio": (pezzi["fermo"], tel),
        "fermo / base": (pezzi["fermo"], pezzi["base"]),
        "fermo / muro": (pezzi["fermo"], mur),
        "pomello / muro": (pom, mur),
        "pomello / telaio": (pom, tel),
        "pomello / fermo": (pom, pezzi["fermo"]),
        "vite pomello / muro": (vite, mur),
        "vite pomello / base": (vite, pezzi["base"]),
        "vite pomello / fermo": (vite, pezzi["fermo"]),
        "vite pomello / telaio": (vite, tel),
        "dado / base": (dad, pezzi["base"]),
        "dado / muro": (dad, mur),
        "vite a muro / base": (vm, pezzi["base"]),
        "vite a muro / telaio": (vm, tel),
    }
    print("\nInterferenze (mm3, devono essere 0):")
    errori = 0
    for nome, (a, b) in controlli.items():
        v = volume_comune(a, b)
        errori += v >= 1e-3
        print(f"  {nome:26s} {v:8.3f}  {'OK' if v < 1e-3 else 'INTERFERENZA'}")

    print(f"\nGioco minimo ammesso: {GIOCO_MIN:.1f} mm (impostato {GIOCO})")
    print(f"Spessore fermo: {FERMO_SP:.1f} mm, calcolato per vite M{VITE_D:.0f} x {VITE_L:.0f}")
    print(f"Ingombro in profondita': {BASE_PROF:.0f} mm dietro il telaio, "
          f"{LINGUA_SPORG:.0f} mm davanti, totale {BASE_PROF + TELAIO_SP + LINGUA_SPORG:.0f} mm")
    print(f"Sporgenza massima dal muro: {X_POMELLO + POMELLO_H:.1f} mm")

    assieme = (
        cq.Assembly()
        .add(pezzi["base"], name="base", color=cq.Color(0.20, 0.45, 0.70))
        .add(pezzi["fermo"], name="fermo", color=cq.Color(0.90, 0.55, 0.15))
        .add(pom, name="pomello", color=cq.Color(0.25, 0.25, 0.25))
        .add(tel, name="telaio", color=cq.Color(0.85, 0.85, 0.85))
    )
    assieme.export(str(out / "assieme.step"))
    if errori:
        raise SystemExit(f"{errori} interferenze: il modello va corretto.")


if __name__ == "__main__":
    main()
