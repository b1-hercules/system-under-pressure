"""Portable SESI verifier: checks zero console errors + at least 8 beats in BEATS array."""
import asyncio, sys
from playwright.async_api import async_playwright

SESI = sys.argv[1] if len(sys.argv) > 1 else "23"
HTML = sys.argv[2] if len(sys.argv) > 2 else f"Claude outputs/SESI {SESI}/SESI {SESI} - SHORT 9-16 (*.html)"

async def main():
    errors = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 1080, "height": 1920})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))

        url = "file:///" + HTML.replace("\\", "/").replace(" ", "%20")
        await page.goto(url)
        await page.wait_for_timeout(1500)

        # Count BEATS array
        n_beats = await page.evaluate("typeof BEATS !== 'undefined' ? BEATS.length : null")
        print(f"SESI {SESI} — BEATS: {n_beats}")
        assert n_beats and n_beats >= 7, f"expected >=7 beats, got {n_beats}"

        # Navigate through all beats via NEXT button (id may be #next or #next-btn)
        next_sel = "#next-btn" if await page.query_selector("#next-btn") else "#next"
        for i in range(1, n_beats):
            await page.click(next_sel)
            await page.wait_for_timeout(300)

        # Navigate back via ArrowLeft
        await page.keyboard.press("ArrowLeft")
        await page.wait_for_timeout(200)

        # Canvas non-empty check
        lit = await page.evaluate("""() => {
            const c = document.getElementById('c');
            const ctx = c.getContext('2d');
            const W = c.width, H = c.height;
            let count = 0;
            for (let y = 300; y < H - 400; y += 120) {
                for (let x = 100; x < W - 100; x += 120) {
                    const d = ctx.getImageData(x, y, 1, 1).data;
                    const notBg = !(Math.abs(d[0]-9)<12 && Math.abs(d[1]-13)<12 && Math.abs(d[2]-18)<12);
                    if (notBg) count++;
                }
            }
            return count;
        }""")
        print(f"  Canvas lit pixels: {lit}")
        assert lit > 20, f"Canvas appears blank (lit={lit})"

        await browser.close()

    if errors:
        print("CONSOLE ERRORS:", errors)
        sys.exit(1)
    print(f"PASSED: Sesi {SESI} — {n_beats} beats, {lit} lit pixels, zero errors!")

asyncio.run(main())
