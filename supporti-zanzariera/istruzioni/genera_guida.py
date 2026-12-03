"""Compone guida.html (illustrazioni + testi + schemi quotati). Il PDF si ottiene con: node pdf.js"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import supporto_zanzariera as s

K, OX, OY = 7.0, 340.0, 300.0
X = lambda x: OX + x * K
Y = lambda y: OY + y * K


def rett(x0, y0, x1, y1, fill, extra=""):
    return f'<rect x="{X(x0):.1f}" y="{Y(y0):.1f}" width="{(x1 - x0) * K:.1f}" height="{(y1 - y0) * K:.1f}" fill="{fill}" stroke="#1c1c1c" stroke-width="1.5" {extra}/>'


def quota_o(x0, x1, y, testo):
    a, b, c = X(x0), X(x1), Y(y)
    return (f'<g class="q"><line x1="{a}" y1="{c}" x2="{b}" y2="{c}"/><line x1="{a}" y1="{c - 6}" x2="{a}" y2="{c + 6}"/>'
            f'<line x1="{b}" y1="{c - 6}" x2="{b}" y2="{c + 6}"/><text x="{(a + b) / 2}" y="{c + 20}" text-anchor="middle">{testo}</text></g>')


def quota_v(y0, y1, x, testo):
    a, b, c = Y(y0), Y(y1), X(x)
    return (f'<g class="q"><line x1="{c}" y1="{a}" x2="{c}" y2="{b}"/><line x1="{c - 6}" y1="{a}" x2="{c + 6}" y2="{a}"/>'
            f'<line x1="{c - 6}" y1="{b}" x2="{c + 6}" y2="{b}"/><text x="{c + 9}" y="{(a + b) / 2 + 5}">{testo}</text></g>')


G, TL, TS = s.GIOCO, s.TELAIO_L, s.TELAIO_SP
fronte, dietro, totale = s.LINGUA_SPORG, s.BASE_PROF, s.BASE_PROF + s.TELAIO_SP + s.LINGUA_SPORG
foro_da_faccia = TS - s.Y_MURO
sporg = s.X_POMELLO + s.POMELLO_H

sezione = f'''<svg viewBox="0 0 920 720" class="schema">
<defs><pattern id="tr" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#9b8a6c" stroke-width="2"/></pattern></defs>
{rett(-30, -40, 0, 58, "url(#tr)")}
<line x1="{X(-26)}" y1="{Y(s.Y_MURO)}" x2="{X(10)}" y2="{Y(s.Y_MURO)}" stroke="#555" stroke-width="5"/>
{rett(0, -dietro, s.BASE_X, 0, "#3b78b5")}
{rett(0, 0, s.LINGUA_X, s.LINGUA_Y, "#3b78b5")}
{rett(G, 0, G + TL, TS, "#f2f2f2")}
<line x1="{X(G + TL)}" y1="{Y(TS / 2)}" x2="{X(G + TL + 9)}" y2="{Y(TS / 2)}" stroke="#777" stroke-width="2" stroke-dasharray="4 3"/>
{rett(s.LINGUA_X, TS, s.X_POMELLO, s.LINGUA_Y, "#e8902a")}
{rett(s.X_POMELLO, s.Y_POMELLO - 10, sporg, s.Y_POMELLO + 10, "#3a3a3a")}
<line x1="{X(0.3)}" y1="{Y(s.Y_POMELLO)}" x2="{X(sporg + 3)}" y2="{Y(s.Y_POMELLO)}" stroke="#bbb" stroke-width="4"/>
<text x="{X(-15)}" y="{Y(-30)}" text-anchor="middle" class="e">MURO</text>
<text x="{X(10)}" y="{Y(-11) + 5}" text-anchor="middle" class="e b">base</text>
<text x="{X(G + TL / 2 + 6)}" y="{Y(TS / 2) + 6}" text-anchor="middle" class="e">telaio</text>
<text x="{X(11.2)}" y="{Y(30)}" text-anchor="middle" class="e">fermo</text>
<text x="{X(G + TL + 10)}" y="{Y(TS / 2) + 5}" class="p">rete</text>
<text x="{X(sporg + 5)}" y="{Y(s.Y_POMELLO) + 5}" class="p">pomello</text>
<text x="{X(12)}" y="{Y(-36)}" class="p">▲ verso la finestra</text>
<text x="{X(12)}" y="{Y(56)}" class="p">▼ verso l'esterno</text>
{quota_o(0, G, 40, f"{G:g}")}
{quota_o(G, G + TL, 40, f"{TL:g}")}
{quota_o(0, sporg, 50, f"sporgenza {sporg:.0f}")}
{quota_v(-dietro, 0, 52, f"{dietro:g}")}
{quota_v(0, TS, 52, f"{TS:g}")}
{quota_v(TS, s.LINGUA_Y, 52, f"{fronte:g}")}
{quota_v(-dietro, s.LINGUA_Y, 64, f"{totale:g} in tutto")}
<g class="q r"><line x1="{X(-36)}" y1="{Y(s.Y_MURO)}" x2="{X(-36)}" y2="{Y(TS)}"/><line x1="{X(-42)}" y1="{Y(s.Y_MURO)}" x2="{X(-26)}" y2="{Y(s.Y_MURO)}"/>
<line x1="{X(-42)}" y1="{Y(TS)}" x2="{X(G)}" y2="{Y(TS)}" stroke-dasharray="5 4"/></g>
<text x="{X(-38)}" y="{Y(-18)}" class="p r" text-anchor="middle">asse foro</text>
<text x="{X(-38)}" y="{Y(16)}" class="p r" text-anchor="middle">{foro_da_faccia:g}</text>
</svg>'''

prospetto = '''<svg viewBox="0 0 800 620" class="schema">
<rect x="150" y="30" width="500" height="560" fill="url(#tr)" stroke="#1c1c1c" stroke-width="1.5"/>
<rect x="240" y="90" width="320" height="430" fill="#fff" stroke="#1c1c1c" stroke-width="1.5"/>
<rect x="225" y="520" width="350" height="16" fill="#8a8a8a" stroke="#1c1c1c" stroke-width="1.5"/>
<rect x="248" y="96" width="304" height="424" fill="#f2f2f2" stroke="#1c1c1c" stroke-width="1.5"/>
<rect x="266" y="114" width="268" height="388" fill="#fff" stroke="#1c1c1c" stroke-width="1"/>
<g stroke="#b9c0c6" stroke-width="1">''' + "".join(
    f'<line x1="{x}" y1="114" x2="{x}" y2="502"/>' for x in range(276, 534, 10)) + "".join(
    f'<line x1="266" y1="{y}" x2="534" y2="{y}"/>' for y in range(124, 502, 10)) + '''</g>
<g fill="#e8902a" stroke="#1c1c1c" stroke-width="1.5">
<rect x="240" y="160" width="22" height="30"/><rect x="538" y="160" width="22" height="30"/>
<rect x="240" y="425" width="22" height="30"/><rect x="538" y="425" width="22" height="30"/></g>
<g class="q"><line x1="248" y1="60" x2="552" y2="60"/><line x1="248" y1="52" x2="248" y2="68"/><line x1="552" y1="52" x2="552" y2="68"/>
<text x="400" y="52" text-anchor="middle">larghezza telaio = larghezza vano − 12 mm</text>
<line x1="600" y1="96" x2="600" y2="175"/><line x1="592" y1="96" x2="608" y2="96"/><line x1="592" y1="175" x2="608" y2="175"/><text x="612" y="140">circa 15 cm</text>
<line x1="600" y1="440" x2="600" y2="520"/><line x1="592" y1="440" x2="608" y2="440"/><line x1="592" y1="520" x2="608" y2="520"/><text x="612" y="485">circa 15 cm</text></g>
<text x="400" y="565" text-anchor="middle" class="p">davanzale: il telaio ci appoggia sopra, niente supporti qui</text>
<text x="80" y="180" class="p" text-anchor="middle">4 supporti</text><line x1="118" y1="176" x2="238" y2="176" stroke="#1c1c1c" stroke-width="1.5"/>
</svg>'''

passi = [
    ("01-pezzi", "Cosa serve per ogni punto di fissaggio",
     "Tre pezzi stampati (base, fermo, pomello) e la ferramenta: una vite M4 × 20 a testa esagonale con il suo dado, "
     "un tassello da 6 mm e una vite da 4,5 × 40 a testa bombata con rondella. Per una finestra prepara quattro set."),
    ("02-dado", "Infila il dado nella base",
     "Gira la base dal lato che andrà contro il muro. Sulla lingua c'è una sede esagonale: premi dentro il dado M4 fino a filo. "
     "Una volta che la base è avvitata al muro il dado non può più uscire."),
    ("03-pomello", "Monta la vite nel pomello",
     "Infila la vite M4 × 20 nel pomello dal lato con la sede esagonale e spingi la testa fino in fondo. "
     "Se entra lasca, una goccia di colla la tiene ferma. La vite deve essere proprio da 20 mm: più lunga tocca il muro."),
    ("04-foro", "Segna e fora la spalletta",
     f"Decidi a che profondità vuoi il telaio. L'asse del foro sta {foro_da_faccia:g} mm più indietro (verso la finestra) "
     "rispetto alla faccia a vista del telaio. Fora da 6 mm, profondo 35 mm, e inserisci il tassello. "
     "I quattro fori devono stare alla stessa profondità: usa una dima o una squadretta appoggiata al filo della facciata."),
    ("05-base", "Fissa la base al muro",
     "Appoggia la base all'intonaco con la lingua rivolta verso l'esterno e avvita, senza stringere a fondo. "
     f"L'asola lascia circa {s.MURO_ASOLA:g} mm di regolazione in profondità: allinea le quattro basi tra loro, poi stringi."),
    ("06-telaio", "Appoggia il telaio alle battute",
     f"Infila il telaio nel vano dall'esterno. Passa accanto alle lingue, che occupano il gioco di {G:g} mm tra profilo e muro, "
     "e si ferma contro le battute delle basi. Sotto appoggia sul davanzale."),
    ("07-fermo", "Metti il fermo",
     "Appoggia il fermo sulla lingua, davanti al telaio: i due labbri abbracciano la lingua sopra e sotto e lo tengono dritto. "
     "Fallo scorrere verso il telaio finché lo tocca."),
    ("08-serraggio", "Stringi il pomello",
     "Infila la vite del pomello nell'asola del fermo e avvita nel dado. Basta la forza delle dita. "
     "Il pomello ha l'asse perpendicolare al muro, quindi gira libero dentro il vano."),
    ("09-finito", "Fatto",
     "Ripeti sugli altri tre punti. Per togliere la zanzariera a fine stagione svita i pomelli, sfila i fermi e tira il telaio verso l'esterno. "
     "Le basi restano al muro per l'anno dopo."),
]

blocchi = "".join(
    f'<section class="passo"><h2><span>{i}</span>{titolo}</h2><img src="immagini/{img}.png" alt="{titolo}"><p>{testo}</p></section>'
    for i, (img, titolo, testo) in enumerate(passi, 1))

html = f'''<!doctype html><html lang="it"><meta charset="utf-8"><title>Supporti zanzariera, guida al montaggio</title>
<style>
@page {{ size: A4; margin: 14mm; }}
body {{ font: 15px/1.5 system-ui, "Segoe UI", Arial, sans-serif; color: #1c1c1c; max-width: 900px; margin: 0 auto; padding: 24px; }}
h1 {{ font-size: 30px; margin: 0 0 4px; }} .sotto {{ color: #555; margin: 0 0 22px; }}
h2 {{ font-size: 20px; margin: 0 0 6px; display: flex; align-items: center; gap: 12px; }}
h2 span {{ background: #d62020; color: #fff; width: 34px; height: 34px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-size: 18px; flex: none; }}
section {{ break-inside: avoid; margin: 0 0 26px; }} .passo img {{ width: 100%; display: block; }}
.passo p, .testo {{ margin: 4px 0 0 46px; }} h3 {{ font-size: 18px; margin: 0 0 8px; }}
.schema {{ width: 100%; max-width: 640px; display: block; margin: 0 auto; font: 600 17px system-ui, Arial, sans-serif; }}
.schema .q line {{ stroke: #1c1c1c; stroke-width: 1.4; }} .schema .q.r line {{ stroke: #d62020; }} .schema .r {{ fill: #d62020; }}
.schema text {{ paint-order: stroke; stroke: #fff; stroke-width: 5px; }} .schema .e {{ font-size: 16px; }} .schema .b {{ fill: #fff; stroke: none; }} .schema .p {{ font-weight: 500; font-size: 15px; }}
table {{ border-collapse: collapse; margin: 6px 0 0; }} td, th {{ border-bottom: 1px solid #ddd; padding: 5px 14px 5px 0; text-align: left; }}
.nota {{ background: #fff6e5; border-left: 4px solid #e8902a; padding: 10px 14px; margin: 0 0 22px; }}
</style>
<h1>Supporti per zanzariera a telaio fisso</h1>
<p class="sotto">Profilo Sangiorgio Linea B 26 × 10 mm, montaggio in luce nel vano murale, lato esterno. Quote in millimetri.</p>
<p class="nota">Il progetto è verificato solo a modello 3D. Stampa un set e provalo su uno spezzone di profilo prima di fare gli altri.</p>

<section><h3>Prima di cominciare: le misure</h3>
{sezione}
<p>Sezione vista dall'alto di un punto di fissaggio. Il telaio va tagliato {2 * G:g} mm più stretto del vano, così restano {G:g} mm di gioco per lato.
Servono {totale:g} mm di spalletta libera in profondità: {dietro:g} dietro il telaio, {TS:g} di profilo, {fronte:g} davanti.
Il pomello sporge {sporg:.0f} mm dal muro e resta davanti alla cornice del telaio, non davanti alla rete.</p></section>

<section><h3>Dove mettere i supporti</h3>
{prospetto}
<p>Due supporti per spalletta, a circa 15 cm dagli angoli del telaio. Oltre 1,5 m di altezza aggiungine uno a metà per lato.
I 15 cm sono un'indicazione mia, non una misura del produttore: adattala alla finestra.</p></section>

{blocchi}

<section><h3>Stampa in PETG</h3>
<table><tr><th>Pezzo</th><th>Faccia sul piatto</th><th>Supporti</th></tr>
<tr><td>Base</td><td>quella che va contro il muro</td><td>no</td></tr>
<tr><td>Fermo</td><td>quella dove appoggia il pomello, labbri in alto</td><td>no</td></tr>
<tr><td>Pomello</td><td>quella piana, sede esagonale in alto</td><td>no</td></tr></table>
<p>4 perimetri, riempimento dal 40% in su, layer 0,2 mm.</p></section>

<section><h3>Cosa resta da fare a parte</h3>
<p>Il gioco di {G:g} mm intorno al telaio va chiuso con uno spazzolino adesivo, altrimenti gli insetti passano dai lati.
Sul davanzale inclinato il telaio appoggia solo su uno spigolo: lì serve uno spazzolino più alto o una guarnizione.</p></section>
</html>'''
Path(__file__).with_name("guida.html").write_text(html, encoding="utf-8")
print("guida.html scritto")
