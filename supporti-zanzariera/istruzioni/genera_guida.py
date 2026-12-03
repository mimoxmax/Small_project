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


ST = 'stroke="#1c1c1c" stroke-width="1.5"'
FR = '<defs><marker id="fr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#d62020"/></marker></defs>'
RETINO = lambda x0, y0, x1, y1, p=10: '<g stroke="#b9c0c6" stroke-width="1">' + "".join(
    f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}"/>' for x in range(x0, x1 + 1, p)) + "".join(
    f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}"/>' for y in range(y0, y1 + 1, p)) + '</g>'

svg_taglio = f'''<svg viewBox="0 0 800 460" class="schema">{FR}
<rect x="250" y="70" width="300" height="340" fill="#f2f2f2" {ST}/><rect x="276" y="96" width="248" height="288" fill="#fff" {ST}/>
<g fill="#3a3a3a" {ST}><rect x="250" y="70" width="26" height="26"/><rect x="524" y="70" width="26" height="26"/><rect x="250" y="384" width="26" height="26"/><rect x="524" y="384" width="26" height="26"/></g>
<g class="q"><line x1="250" y1="42" x2="550" y2="42"/><line x1="250" y1="34" x2="250" y2="50"/><line x1="550" y1="34" x2="550" y2="50"/>
<text x="400" y="30" text-anchor="middle">larghezza telaio = larghezza vano − {2 * G:g} mm</text>
<line x1="590" y1="70" x2="590" y2="410"/><line x1="582" y1="70" x2="598" y2="70"/><line x1="582" y1="410" x2="598" y2="410"/>
<text x="602" y="236">altezza telaio =</text><text x="602" y="260">altezza vano − 3 mm</text>
<line x1="276" y1="440" x2="524" y2="440"/><line x1="276" y1="432" x2="276" y2="448"/><line x1="524" y1="432" x2="524" y2="448"/>
<text x="400" y="434" text-anchor="middle" class="p">lunghezza barra</text></g>
<text x="60" y="88" class="p">angolare</text><line x1="130" y1="84" x2="258" y2="84" {ST}/>
<text x="60" y="240" class="p">barra di profilo</text><line x1="178" y1="236" x2="262" y2="236" {ST}/>
</svg>'''

svg_angolari = f'''<svg viewBox="0 0 800 400" class="schema">{FR}
<path d="M250 90 h70 v22 h70 v26 h-70 v0 h-22 v70 h-26 v-70 h-22 z" fill="#3a3a3a" {ST}/>
<rect x="440" y="107" width="250" height="36" fill="#f2f2f2" {ST}/><rect x="440" y="116" width="250" height="18" fill="#fff" stroke="#999" stroke-dasharray="4 3"/>
<rect x="263" y="250" width="36" height="130" fill="#f2f2f2" {ST}/><rect x="272" y="250" width="18" height="130" fill="#fff" stroke="#999" stroke-dasharray="4 3"/>
<line x1="432" y1="125" x2="398" y2="125" stroke="#d62020" stroke-width="5" marker-end="url(#fr)"/>
<line x1="281" y1="244" x2="281" y2="216" stroke="#d62020" stroke-width="5" marker-end="url(#fr)"/>
<text x="120" y="80" class="p">angolare in plastica</text><line x1="200" y1="88" x2="252" y2="100" {ST}/>
<text x="500" y="90" class="p">barra orizzontale</text><text x="320" y="330" class="p">barra verticale</text>
</svg>'''

svg_rete = f'''<svg viewBox="0 0 800 400" class="schema">{FR}
<path d="M210 200 h150 v58 h64 v-58 h166 v130 h-380 z" fill="#f2f2f2" {ST}/>
<path d="M80 196 H366 V250 H418 V196 H470" fill="none" stroke="#5a6770" stroke-width="3" stroke-dasharray="7 4"/>
<circle cx="392" cy="110" r="22" fill="#3a3a3a" {ST}/>
<line x1="392" y1="140" x2="392" y2="212" stroke="#d62020" stroke-width="5" marker-end="url(#fr)"/>
<text x="430" y="104" class="p">tondino in gomma</text><text x="430" y="126" class="p">(si preme nella cava)</text>
<text x="80" y="180" class="p">rete</text><text x="490" y="190" class="p">eccesso da rifilare</text>
<text x="400" y="290" text-anchor="middle" class="e">profilo (sezione)</text>
<text x="400" y="372" text-anchor="middle" class="p">schema indicativo: la forma reale della cava può essere diversa</text>
</svg>'''

svg_rifilo = f'''<svg viewBox="0 0 800 440" class="schema">{FR}
<rect x="228" y="48" width="344" height="364" fill="none" stroke="#7a5c2e" stroke-width="7" stroke-dasharray="2 3"/>
<rect x="236" y="56" width="328" height="348" fill="#f2f2f2" {ST}/>{RETINO(266, 86, 534, 374)}
<rect x="262" y="82" width="276" height="296" fill="none" stroke="#3a3a3a" stroke-width="5"/>
<rect x="278" y="98" width="244" height="264" fill="none" stroke="#999" stroke-width="1"/>
<text x="40" y="150" class="p">tondino</text><line x1="110" y1="146" x2="260" y2="146" {ST}/>
<text x="40" y="250" class="p">spazzolino adesivo</text><text x="40" y="272" class="p">sul bordo esterno</text><line x1="200" y1="246" x2="226" y2="246" {ST}/>
<text x="600" y="150" class="p">rete rifilata a filo</text><text x="600" y="172" class="p">del tondino</text><line x1="596" y1="146" x2="540" y2="146" {ST}/>
</svg>'''

passi_telaio = [
    (svg_taglio, "Misura il vano e taglia il profilo",
     f"Misura larghezza e altezza del vano in tre punti e tieni la più piccola. Il telaio finito deve essere {2 * G:g} mm più stretto del vano "
     "e circa 3 mm più basso, così entra senza forzare e appoggia sul davanzale. "
     "La lunghezza delle barre dipende dagli angolari: misura quanto ingombra un angolare sul lato e toglilo due volte dalla misura del telaio. "
     "Questo dato non l'ho trovato nelle schede del produttore, va rilevato sul pezzo. Taglia a 90° con seghetto per metalli o troncatrice e sbava i tagli."),
    (svg_angolari, "Unisci le barre con gli angolari",
     "Infila i quattro angolari in plastica nelle barre, a pressione. Controlla che le cave per la rete siano tutte sullo stesso lato "
     "e che il telaio sia in squadra: le due diagonali devono essere uguali."),
    (svg_rete, "Stendi la rete e bloccala col tondino",
     "Appoggia il telaio su un piano con la cava verso l'alto. Stendi la rete lasciando qualche centimetro in più su ogni lato. "
     "Premi il tondino nella cava partendo da un lato corto, poi fai il lato opposto tenendo la rete tesa, infine i due lati lunghi. "
     "Con un rullino per zanzariere si fa meglio che con le dita. Non tirare troppo, altrimenti le barre si incurvano verso l'interno."),
    (svg_rifilo, "Rifila la rete e metti lo spazzolino",
     f"Taglia la rete in eccesso con un cutter, a filo del tondino. Poi incolla lo spazzolino adesivo sul bordo esterno del telaio, tutto intorno: "
     f"chiude i {G:g} mm di gioco verso il muro. In corrispondenza dei quattro supporti interrompilo per circa 3 cm, lì passa la lingua della base."),
]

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

def blocco(i, figura, titolo, testo):
    fig = figura if figura.startswith("<svg") else f'<img src="immagini/{figura}.png" alt="{titolo}">'
    return f'<section class="passo"><h2><span>{i}</span>{titolo}</h2>{fig}<p>{testo}</p></section>'


n_t = len(passi_telaio)
blocchi_telaio = "".join(blocco(i, *p) for i, p in enumerate(passi_telaio, 1))
blocchi = "".join(blocco(i, *p) for i, p in enumerate(passi, n_t + 1))

materiali = f'''<section><h3>Tutto quello che serve per una finestra</h3>
<table>
<tr><th>Elemento</th><th>Quantità</th><th>Note</th></tr>
<tr><td colspan="3" class="gr">Telaio</td></tr>
<tr><td>Profilo Sangiorgio Linea B 26 × 10</td><td>perimetro del telaio</td><td>barre da 3 m</td></tr>
<tr><td>Angolari in plastica Linea B</td><td>4</td><td></td></tr>
<tr><td>Rete per zanzariera</td><td>misura del telaio + 5 cm per lato</td><td>fibra di vetro o alluminio</td></tr>
<tr><td>Tondino in gomma per Linea B</td><td>perimetro del telaio</td><td>venduto in blister da 2 m</td></tr>
<tr><td>Spazzolino adesivo</td><td>perimetro del telaio</td><td>altezza 7 mm circa, per chiudere {G:g} mm di gioco</td></tr>
<tr><td colspan="3" class="gr">Supporti stampati in PETG</td></tr>
<tr><td>Base</td><td>4</td><td>base.stl</td></tr>
<tr><td>Fermo</td><td>4</td><td>fermo.stl</td></tr>
<tr><td>Pomello</td><td>4</td><td>pomello.stl</td></tr>
<tr><td colspan="3" class="gr">Ferramenta</td></tr>
<tr><td>Vite M4 × 20 testa esagonale</td><td>4</td><td>inox A2, sta all'aperto</td></tr>
<tr><td>Dado M4 esagonale</td><td>4</td><td>inox A2</td></tr>
<tr><td>Tassello in nylon Ø6</td><td>4</td><td></td></tr>
<tr><td>Vite 4,5 × 40 testa bombata</td><td>4</td><td>inox</td></tr>
<tr><td>Rondella Ø5 × 10</td><td>4</td><td>inox</td></tr>
<tr><td colspan="3" class="gr">Attrezzi</td></tr>
<tr><td colspan="3">Metro e calibro, seghetto per metalli o troncatrice, lima, cutter, rullino per tondino, trapano con punta da muro Ø6, cacciavite, matita e squadretta.</td></tr>
</table>
<p>Oltre 1,5 m di altezza i supporti diventano 6, e con loro la ferramenta.</p></section>'''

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
.gr {{ font-weight: 700; padding-top: 12px; }} .parte {{ font-size: 22px; border-bottom: 3px solid #d62020; padding-bottom: 6px; margin: 34px 0 18px; }}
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

{materiali}

<h3 class="parte">Parte 1. Assemblare il telaio</h3>
{blocchi_telaio}

<h3 class="parte">Parte 2. Montare i supporti e posizionare la zanzariera</h3>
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
