# Supporti per zanzariera a telaio fisso

Supporto smontabile per un telaio in profilo Sangiorgio Linea B (26 x 10 mm) montato in luce nel vano murale, lato esterno.

![anteprima](export/anteprima.png)

## Pezzi

Per ogni punto di fissaggio:

| Pezzo | File | Note |
|---|---|---|
| Base | `export/base.stl` | si avvita alla spalletta, dietro il telaio |
| Piastrina | `export/piastrina.stl` | va davanti al telaio, le gambe entrano nel gioco |
| Pomello | `export/pomello.stl` | riceve la testa della vite M4 |

Ferramenta per ogni punto: una vite M4 x 30 a testa esagonale, un dado M4, un tassello da 6 mm con vite a testa bombata e rondella.

Per una finestra servono 4 punti, due per spalletta. Oltre 1,5 m di altezza meglio 6.

## Stampa (PETG)

- Base: faccia a muro sul piatto (quella con la fessura del dado). Nessun supporto.
- Piastrina: faccia esterna sul piatto, gambe verso l'alto.
- Pomello: faccia piana sul piatto, sede esagonale verso l'alto.
- 4 perimetri, riempimento 40% o più, layer 0,2 mm.

## Montaggio

1. Infila il dado M4 nella fessura sulla faccia a muro della base.
2. Fissa la base alla spalletta. L'asola permette di regolare la profondità di circa 5 mm.
3. Appoggia il telaio alle battute.
4. Metti la piastrina con le gambe nel gioco tra telaio e muro e stringi il pomello.

La stessa base va bene sulle due spallette: su un lato si monta con il pomello in basso, sull'altro capovolta.

## Modificare le misure

Tutte le quote sono in testa a `supporto_zanzariera.py`. Le più utili:

- `GIOCO`: spazio tra telaio e spalletta per lato. Con vite M4 il minimo è 6 mm.
- `TOLL`: tolleranza di stampa sugli accoppiamenti.
- `TELAIO_SP`, `TELAIO_L`: sezione del profilo.

```
pip install cadquery matplotlib
python supporto_zanzariera.py   # rigenera STL e STEP e controlla le interferenze
python anteprima.py             # rigenera l'immagine
```
