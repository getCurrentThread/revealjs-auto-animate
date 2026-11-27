// usage: PW=<npm root -g>/playwright node aa-frames.js <deck.html with forward slashes> <outdir> <slide (1-based)> [ms,ms,...]
// Shows every fragment of the slide, presses -> once like a learner, and screenshots the in-between frames
// as <outdir>/f-<slide>-<ms>.png. Look at them (or stitch a GIF): ends-only stills hide flicker and doubled paths.
const { chromium } = require(process.env.PW);
(async () => {
  const [file, out, n, list] = process.argv.slice(2);
  const times = (list || '80,200,320,450,600,800,1300').split(',').map(Number);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file:///' + file);
  await p.waitForFunction(() => window.Reveal && Reveal.isReady());
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(n => Reveal.slide(n - 1, 0, 99), +n);   // 99: all fragments of this slide shown
  await p.waitForTimeout(900);
  await p.screenshot({ path: `${out}/f-${n}-0000.png` });
  await p.evaluate(() => Reveal.next());
  const t0 = Date.now();
  for (const t of times) {
    await p.waitForTimeout(Math.max(0, t - (Date.now() - t0)));
    await p.screenshot({ path: `${out}/f-${n}-${String(t).padStart(4, '0')}.png` });
  }
  await b.close();
})();
