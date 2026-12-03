// Definizione dei passaggi. Coordinate in mm: X dal muro, Y verso l'esterno, Z verticale.
// ogg: oggetti visibili con il loro spostamento; frecce: movimento;
// note: etichette con ancora 3D, colonna (s = sinistra, d = destra) e quota verticale in pixel.
const ESTERNO = [1.0, 0.95, 0.55];
const MONTATO = { muro: [0, 0, 0], tassello: [0, 0, 0], dado: [0, 0, 0], base: [0, 0, 0], vitemuro: [0, 0, 0] };
const COL_TELAIO = { telaio: [0, 0, 0], rete: [0, 0, 0] };
window.PASSI = [
  { id: "01-pezzi", cam: [0.35, 1, 0.5], largo: 0.44,
    ogg: { dado: [-20, 0, 0], base: [0, 0, 0], fermo: [24, 0, 0], pomello: [44, 0, 0], vite: [66, 0, 0],
           tassello: [-6, 0, 45], vitemuro: [50, 0, 45] },
    note: [
      { at: [40, -12, 65], t: "vite a muro 4,5 × 40\ncon rondella", lato: "s", y: 130 },
      { at: [64, 22, 29], t: "POMELLO\n(stampato)", lato: "s", y: 300 },
      { at: [92, 22, 20], t: "vite M4 × 20\ntesta esagonale", lato: "s", y: 470 },
      { at: [35, 22, 6], t: "FERMO\n(stampato)", lato: "s", y: 680 },
      { at: [-26, -12, 65], t: "tassello Ø6", lato: "d", y: 140 },
      { at: [10, -10, 40], t: "BASE\n(stampata)", lato: "d", y: 270 },
      { at: [-19, 22, 20], t: "dado M4", lato: "d", y: 520 } ] },
  { id: "02-dado", cam: [-1, 0.75, 0.5],
    ogg: { base: [0, 0, 0], dado: [-22, 0, 0] },
    frecce: [{ a: [-17, 22, 20], b: [-2, 22, 20] }],
    note: [
      { at: [-20, 22, 24], t: "dado M4", lato: "s", y: 240 },
      { at: [0, 26, 20], t: "sede esagonale\nper il dado", lato: "s", y: 640 },
      { at: [0, -16, 34], t: "faccia che va\ncontro l'intonaco", lato: "d", y: 170 },
      { at: [0, -12, 20], t: "asola per la\nvite a muro", lato: "d", y: 640 } ] },
  { id: "03-pomello", cam: ESTERNO, largo: 0.34,
    ogg: { pomello: [0, 0, 0], vite: [22, 0, 0] },
    frecce: [{ a: [46, 22, 31], b: [30, 22, 31] }],
    note: [
      { at: [44, 22, 22], t: "vite M4 × 20", lato: "s", y: 260 },
      { at: [20, 30, 24], t: "pomello", lato: "d", y: 240 },
      { at: [23.7, 25, 20], t: "sede esagonale\nper la testa", lato: "d", y: 640 } ] },
  { id: "04-foro", cam: ESTERNO,
    ogg: { muro: [0, 0, 0], tassello: [42, 0, 0] },
    frecce: [{ a: [40, -12, 29], b: [6, -12, 29] }],
    note: [
      { at: [0, -38, 50], t: "verso la finestra", lato: "s", y: 150 },
      { at: [30, -12, 20], t: "tassello Ø6", lato: "s", y: 330 },
      { at: [0, -12, 20], t: "foro Ø6 mm\nprofondo 35 mm", lato: "s", y: 640 },
      { at: [0, 30, 50], t: "spalletta\n(intonaco)", lato: "d", y: 170 },
      { at: [-10, 52, 10], t: "facciata", lato: "d", y: 640 } ] },
  { id: "05-base", cam: ESTERNO,
    ogg: { muro: [0, 0, 0], tassello: [0, 0, 0], dado: [30, 0, 0], base: [30, 0, 0], vitemuro: [72, 0, 0] },
    frecce: [{ a: [28, -11, 48], b: [4, -11, 48] }, { a: [76, -12, 29], b: [56, -12, 29] }],
    note: [
      { at: [45, -10, 40], t: "base con il dado\ngià inserito", lato: "s", y: 150 },
      { at: [80, -12, 20], t: "vite 4,5 × 40\ncon rondella", lato: "s", y: 400 },
      { at: [33, 30, 30], t: "lingua verso\nl'esterno", lato: "d", y: 660 } ] },
  { id: "06-telaio", cam: ESTERNO,
    ogg: { ...MONTATO, telaio: [0, 48, 0], rete: [0, 48, 0] },
    frecce: [{ a: [20, 46, 52], b: [20, 14, 52] }],
    note: [
      { at: [16, 0, 38], t: "battuta", lato: "s", y: 200 },
      { at: [38, 53, 4], t: "rete", lato: "s", y: 640 },
      { at: [20, 58, 55], t: "telaio della\nzanzariera", lato: "d", y: 200 },
      { at: [5.7, 28, 26], t: "lingua", lato: "d", y: 660 } ] },
  { id: "07-fermo", cam: ESTERNO,
    ogg: { ...MONTATO, ...COL_TELAIO, fermo: [30, 4, 0] },
    frecce: [{ a: [34, 26, 40], b: [10, 26, 40] }],
    note: [
      { at: [44, 28, 30], t: "fermo", lato: "s", y: 260 },
      { at: [38, 16, 12], t: "poi spingilo\ncontro il telaio", lato: "s", y: 640 },
      { at: [5.7, 30, 32], t: "i labbri abbracciano\nla lingua", lato: "d", y: 660 } ] },
  { id: "08-serraggio", cam: ESTERNO,
    ogg: { ...MONTATO, ...COL_TELAIO, fermo: [0, 0, 0], pomello: [30, 0, 0], vite: [30, 0, 0] },
    frecce: [{ a: [46, 22, 34], b: [24, 22, 34] }],
    note: [
      { at: [50, 22, 28], t: "pomello con vite:\nstringi a mano", lato: "s", y: 260 },
      { at: [16.7, 12, 34], t: "fermo a contatto\ncol telaio", lato: "d", y: 200 } ] },
  { id: "09-finito", cam: ESTERNO,
    ogg: { ...MONTATO, ...COL_TELAIO, fermo: [0, 0, 0], pomello: [0, 0, 0], vite: [0, 0, 0] },
    note: [
      { at: [23.7, 22, 27], t: "per smontare svita\nil pomello e togli\nil fermo", lato: "s", y: 260 },
      { at: [20, 10, 55], t: "il telaio esce\nverso l'esterno", lato: "d", y: 180 } ] },
];
