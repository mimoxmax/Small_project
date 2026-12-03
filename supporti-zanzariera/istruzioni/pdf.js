// Uso: node pdf.js  -> scrive guida.pdf a partire da guida.html
const { chromium } = require("playwright"); const path = require("path");
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.goto("file://" + path.join(__dirname, "guida.html")); await pg.waitForLoadState("networkidle");
  await pg.pdf({ path: path.join(__dirname, "guida.pdf"), format: "A4", printBackground: true });
  await pg.setViewportSize({ width: 950, height: 1200 });
  await pg.screenshot({ path: process.argv[2] || "/dev/null", fullPage: true });
  await br.close();
})();
