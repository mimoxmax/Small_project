// Uso: node rendi.js /percorso/three.min.js   -> scrive immagini/NN-nome.png
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
(async () => {
  const three = process.argv[2], qui = __dirname, out = path.join(qui, "immagini");
  fs.mkdirSync(out, { recursive: true });
  const br = await chromium.launch({ args: ["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const pg = await br.newPage({ viewport: { width: 1200, height: 720 }, deviceScaleFactor: 2 });
  pg.on("console", m => { if (m.type() === "error") console.log("ERRORE:", m.text()); });
  pg.on("pageerror", e => console.log("ERRORE PAGINA:", e.message));
  await pg.goto("file://" + path.join(qui, "pagina.html"));
  for (const f of [three, path.join(qui, "scena.js"), path.join(qui, "passi.js")]) await pg.addScriptTag({ path: f });
  await pg.evaluate(() => prepara());
  const n = await pg.evaluate(() => PASSI.length);
  for (let i = 0; i < n; i++) {
    const id = await pg.evaluate(k => disegna(k), i);
    await (await pg.$("#quadro")).screenshot({ path: path.join(out, id + ".png") });
    console.log(id);
  }
  await br.close();
})();
