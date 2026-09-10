"""Verify Sesi 08 HTML: zero console errors, 7-beat navigation, screenshots."""
import asyncio, os, sys
from playwright.async_api import async_playwright

HTML = r"D:/SYSTEM-UNDER-PRESSURE/Claude outputs/SESI 08/SESI 08 - SHORT 9-16 (Membesarkan atau Memperbanyak).html"
OUT = r"D:/SYSTEM-UNDER-PRESSURE/_tools/sesi08_shots"
os.makedirs(OUT, exist_ok=True)

async def main():
    errors = []
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 540, "height": 960})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        await page.goto("file:///" + HTML.replace("\\", "/").replace(" ", "%20"))
        await page.wait_for_timeout(1500)

        # check exports
        beats = await page.evaluate("window.__BEATS")
        print("BEATS count:", beats)
        assert beats == 7, f"expected 7 beats, got {beats}"

        for i in range(7):
            await page.evaluate(f"window.__setBeat({i})")
            await page.wait_for_timeout(700)
            await page.screenshot(path=os.path.join(OUT, f"beat_{i}.png"))
            pill = await page.evaluate("document.getElementById('beat-pill').innerText")
            print(f"beat {i}: pill='{pill}'")

        # keyboard nav test
        await page.evaluate("window.__setBeat(0)")
        await page.keyboard.press("ArrowRight")
        cur = await page.evaluate("window.__setBeat ? (window.__lastBeat || 0) : 0")
        # read current beat via nav pill
        pill = await page.evaluate("document.getElementById('beat-pill').innerText")
        print("after ArrowRight:", pill)

        await browser.close()

    if errors:
        print("CONSOLE ERRORS:", errors)
        sys.exit(1)
    print("PASSED: Sesi 08 verified with zero errors!")

asyncio.run(main())
