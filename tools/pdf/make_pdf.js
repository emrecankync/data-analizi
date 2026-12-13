// pandoc'un ürettiği tek parça HTML'i Chromium ile A4 PDF'e basar.
// Kullanım: node tools/pdf/make_pdf.js <girdi.html> <cikti.pdf>
const { chromium } = require('playwright');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + require('path').resolve(inp), { waitUntil: 'networkidle' });
  await page.pdf({
    path: out, format: 'A4', printBackground: true, preferCSSPageSize: true,
    displayHeaderFooter: true,
    headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#8a8984;padding:0 17mm;display:flex;justify-content:space-between"><span>Boeing mi, Airbus mu? — FAA SDR analizi</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
  });
  await browser.close();
})();
