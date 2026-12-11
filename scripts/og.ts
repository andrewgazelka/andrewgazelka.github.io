/**
 * Renders the share images into static/og/<slug>.jpg (1200×630) from the /og/<slug> route.
 * Run after adding or retitling a paper: `bun run og`. Needs Google Chrome installed locally.
 */
import { chromium } from 'playwright';
import { papers } from '../src/lib/papers.ts';

const port = 5199;
const server = Bun.spawn(['bunx', 'vite', 'dev', '--port', String(port), '--strictPort', '--bypass-lock'], { stdout: 'ignore', stderr: 'inherit' });
try {
  for (let i = 0; ; i++) {
    try { if ((await fetch(`http://localhost:${port}/`)).ok) break; } catch {}
    if (i > 60) throw new Error('dev server did not start');
    await Bun.sleep(250);
  }
  const browser = await chromium.launch({ channel: 'chrome' });
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  for (const slug of ['home', ...papers.map((p) => p.slug)]) {
    await page.goto(`http://localhost:${port}/og/${slug}/`, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(1800); // canvas fades in over 1.2s
    await page.screenshot({ path: `static/og/${slug}.jpg`, type: 'jpeg', quality: 90 });
    console.log(`static/og/${slug}.jpg`);
  }
  await browser.close();
} finally {
  server.kill();
}
