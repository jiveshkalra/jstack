#!/usr/bin/env node
// Renders explainer slides to PNG with Playwright (1920x1080).
// Usage: node slides.mjs <deck.json> <out-dir> [--playwright <dir containing package.json of playwright>]
// deck.json: { "css": "<theme css>", "assets": "<dir, relative to deck.json, for images>",
//              "slides": [ { "id": "01", "body": "<section>...</section>" } ] }
// Writes <out-dir>/html/NN.html (inspectable) and <out-dir>/png/NN.png.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const argv = process.argv.slice(2);
const pwFlag = argv.indexOf('--playwright');
const pwDir = pwFlag >= 0 ? argv[pwFlag + 1] : process.env.PLAYWRIGHT_DIR;
const pos = argv.filter((a, i) => !a.startsWith('--') && (pwFlag < 0 || (i !== pwFlag && i !== pwFlag + 1)));
if (pos.length < 2) {
  console.error('usage: slides.mjs <deck.json> <out-dir> [--playwright <dir>]');
  process.exit(2);
}
const [deckPath, outDir] = pos.map((p) => path.resolve(p));
const deck = JSON.parse(fs.readFileSync(deckPath, 'utf8'));
const deckDir = path.dirname(deckPath);
const assetsDir = path.resolve(deckDir, deck.assets || '.');

// Playwright must be installed somewhere the caller can point to; nothing private is hard-coded.
const req = pwDir ? createRequire(path.join(path.resolve(pwDir), 'package.json')) : createRequire(path.join(process.cwd(), 'x.js'));
let chromium;
try {
  ({ chromium } = req('playwright'));
} catch (e) {
  console.error('Playwright not found. Pass --playwright <dir> or set PLAYWRIGHT_DIR. ' + e.message);
  process.exit(1);
}

const htmlDir = path.join(outDir, 'html');
const pngDir = path.join(outDir, 'png');
fs.mkdirSync(htmlDir, { recursive: true });
fs.mkdirSync(pngDir, { recursive: true });

const shell = (id, body) => `<!doctype html><html lang="en"><head><meta charset="utf-8">
<base href="${pathToFileURL(assetsDir + path.sep).href}">
<style>${deck.css || ''}
html,body{margin:0;width:1920px;height:1080px;overflow:hidden}
.slide{width:1920px;height:1080px;box-sizing:border-box;position:relative;overflow:hidden}
</style></head><body><div class="slide" data-id="${id}">${body}</div></body></html>`;

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  for (const s of deck.slides) {
    const htmlPath = path.join(htmlDir, `${s.id}.html`);
    fs.writeFileSync(htmlPath, shell(s.id, s.body));
    await page.goto(pathToFileURL(htmlPath).href, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(() => Promise.all([...document.images].map((im) => im.complete ? 1 : new Promise((r) => { im.onload = im.onerror = r; }))));
    const pngPath = path.join(pngDir, `${s.id}.png`);
    await page.screenshot({ path: pngPath, clip: { x: 0, y: 0, width: 1920, height: 1080 } });
    console.log('png', pngPath);
  }
} finally {
  await browser.close();
}
