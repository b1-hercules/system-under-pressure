"""Programmatic pixel-probe per beat: proves each beat draws real distinct content."""
import asyncio
from playwright.async_api import async_playwright

HTML = r"D:/SYSTEM-UNDER-PRESSURE/Claude outputs/SESI 08/SESI 08 - SHORT 9-16 (Membesarkan atau Memperbanyak).html"

async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 540, "height": 960})
        await page.goto("file:///" + HTML.replace("\\", "/").replace(" ", "%20"))
        await page.wait_for_timeout(800)

        # Sample a grid of pixels from the real 1080x1920 canvas and summarize
        probe_js = """
        () => {
          const c = document.getElementById('c');
          const ctx = c.getContext('2d');
          const W = c.width, H = c.height;
          const pts = [];
          for (let y = 200; y < H - 300; y += 80) {
            for (let x = 100; x < W - 100; x += 80) {
              const d = ctx.getImageData(x, y, 1, 1).data;
              pts.push([x, y, d[0], d[1], d[2]]);
            }
          }
          // count non-background pixels (#090D12 = 9,13,18)
          const lit = pts.filter(p => !(Math.abs(p[2]-9)<12 && Math.abs(p[3]-13)<12 && Math.abs(p[4]-18)<12));
          // unique-ish colors
          const colors = {};
          lit.forEach(p => { const k = p[2]+','+p[3]+','+p[4]; colors[k] = (colors[k]||0)+1; });
          const top = Object.entries(colors).sort((a,b)=>b[1]-a[1]).slice(0,6);
          return { total: pts.length, lit: lit.length, top };
        }
        """
        for i in range(7):
            await page.evaluate(f"window.__setBeat({i})")
            await page.wait_for_timeout(600)
            res = await page.evaluate(probe_js)
            print(f"beat {i}: lit {res['lit']}/{res['total']}  top-colors {res['top']}")
        await browser.close()

asyncio.run(main())
