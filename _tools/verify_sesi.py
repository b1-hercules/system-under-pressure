"""Verify a SESI HTML: zero console errors + N-beat navigation + pixel probe."""
import asyncio, os, sys
from playwright.async_api import async_playwright

SESI = sys.argv[1] if len(sys.argv) > 1 else "29"
HTML = sys.argv[2]

PROBE = """
() => {
  const c = document.getElementById('c');
  const ctx = c.getContext('2d');
  const W = c.width, H = c.height;
  const pts = [];
  for (let y = 200; y < H - 320; y += 80) {
    for (let x = 100; x < W - 100; x += 80) {
      const d = ctx.getImageData(x, y, 1, 1).data;
      pts.push([d[0], d[1], d[2]]);
    }
  }
  const lit = pts.filter(p => !(Math.abs(p[0]-9)<12 && Math.abs(p[1]-13)<12 && Math.abs(p[2]-18)<12));
  const colors = {};
  lit.forEach(p => { const k = p[0]+','+p[1]+','+p[2]; colors[k] = (colors[k]||0)+1; });
  return { total: pts.length, lit: lit.length,
           top: Object.entries(colors).sort((a,b)=>b[1]-a[1]).slice(0,4) };
}
"""

async def main():
    errors = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 540, "height": 960})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto("file:///" + HTML.replace("\\", "/").replace(" ", "%20"))
        await page.wait_for_timeout(1200)

        n = await page.evaluate("window.__BEATS")
        print(f"SESI {SESI} — BEATS: {n}")
        assert n and n >= 7, f"expected >=7 beats, got {n}"

        for i in range(n):
            await page.evaluate(f"window.__setBeat({i})")
            await page.wait_for_timeout(550)
            res = await page.evaluate(PROBE)
            pill = await page.evaluate("document.getElementById('beat-pill').innerText")
            print(f"  beat {i}: {pill:14s} lit {res['lit']:3d}/{res['total']}  {res['top'][:3]}")

        # keyboard nav
        await page.evaluate("window.__setBeat(0)")
        await page.keyboard.press("ArrowRight")
        await page.wait_for_timeout(200)
        print("  ArrowRight →", await page.evaluate("document.getElementById('beat-pill').innerText"))
        await browser.close()

    if errors:
        print("CONSOLE ERRORS:", errors); sys.exit(1)
    print(f"PASSED: Sesi {SESI} verified with zero errors!")

asyncio.run(main())
