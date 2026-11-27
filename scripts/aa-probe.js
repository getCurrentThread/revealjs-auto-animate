// usage: PW=<npm root -g>/playwright node aa-probe.js <deck.html with forward slashes> <from,to> ...   (1-based slide numbers)
// For each pair: a fresh page, go from -> to, print whether auto-animate ran and which data-ids paired.
// A fresh page per pair matters: data-auto-animate-target attributes from earlier pairs stay behind.
const { chromium } = require(process.env.PW);
(async () => {
  const [file, ...pairs] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const pr of pairs) {
    const [f, t] = pr.split(',').map(Number);
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file:///' + file);
    await p.waitForFunction(() => window.Reveal && Reveal.isReady());
    await p.evaluate(f => Reveal.slide(f - 1, 0, -1), f);   // -1: no fragment shown (0 would show the first)
    await p.waitForTimeout(600);
    await p.evaluate(t => Reveal.slide(t - 1, 0, -1), t);
    await p.waitForTimeout(150);
    const r = await p.evaluate(() => {
      const s = Reveal.getCurrentSlide();
      const ids = [...s.querySelectorAll('[data-id][data-auto-animate-target]:not([data-auto-animate-target="unmatched"])')].map(e => e.dataset.id);
      return { ran: s.dataset.autoAnimate === 'running', paired: ids };
    });
    console.log(`${f}->${t}:`, JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
