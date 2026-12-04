const puppeteer = require('/root/node_modules/puppeteer');
(async () => {
  const [file, out, w, h, dsf] = process.argv.slice(2);
  const browser = await puppeteer.launch({
    headless: 'new',
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage',
           '--disable-gpu', '--hide-scrollbars', '--font-render-hinting=none']
  });
  try {
    const page = await browser.newPage();
    await page.setViewport({ width: parseInt(w || '1400'), height: parseInt(h || '900'),
                             deviceScaleFactor: parseFloat(dsf || '2') });
    await page.goto('file://' + file, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await new Promise(r => setTimeout(r, 400));
    const H = await page.evaluate(() => Math.ceil(document.documentElement.scrollHeight));
    await page.screenshot({ path: out, clip: { x: 0, y: 0,
      width: parseInt(w || '1400'), height: Math.min(H, parseInt(h || '4000')) } });
    console.log('ok ' + out + ' h=' + H);
  } finally {
    await browser.close();
  }
})();