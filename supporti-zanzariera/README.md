# Supporti per zanzariera a telaio fisso

Supporto smontabile per un telaio in profilo Sangiorgio Linea B (26 x 10 mm) montato in luce nel vano murale, lato esterno.

La guida illustrata al montaggio è in [`istruzioni/guida.pdf`](istruzioni/guida.pdf) (stessa cosa in `istruzioni/guida.html`, immagini singole in `istruzioni/immagini/`).

![montato](istruzioni/immagini/09-finito.png)

## Pezzi

Per ogni punto di fissaggio:

| Pezzo | File | Note |
|---|---|---|
| Base | `export/base.stl` | si avvita alla spalletta dietro il telaio; la lingua passa nel gioco e sporge davanti |
| Fermo | `export/fermo.stl` | si appoggia alla lingua, davanti al telaio |
| Pomello | `export/pomello.stl` | stringe il fermo, asse perpendicolare al muro |

Ferramenta per ogni punto: una vite M4 x 20 a testa esagonale, un dado M4, un tassello da 6 mm con vite 4,5 x 40 a testa bombata e rondella.

Servono 6 mm di gioco per lato tra telaio e spalletta e 56 mm di spalletta libera in profondità.

## Modificare le misure

Tutte le quote sono in testa a `supporto_zanzariera.py`. Le più utili: `GIOCO`, `TOLL` (tolleranza di stampa), `TELAIO_SP`, `TELAIO_L`, `VITE_L`.

```
pip install cadquery
python supporto_zanzariera.py        # rigenera STL e STEP, controlla le interferenze (muro compreso)
```

Per rigenerare anche la guida servono Node con Playwright e three.js 0.149:

```
cd istruzioni
python genera_scena.py               # mesh dei pezzi
node rendi.js /percorso/three.min.js # immagini dei passaggi
python genera_guida.py && node pdf.js
```

Il progetto è verificato solo a modello: stampa un set e provalo su uno spezzone di profilo prima di fare gli altri.
