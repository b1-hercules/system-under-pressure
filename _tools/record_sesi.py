import asyncio
import os
import sys
import subprocess
import time
import shutil
from playwright.async_api import async_playwright

async def record_session(sesi_num_str):
    sesi_dir = f"SESI {sesi_num_str.zfill(2)}"
    base_dir = os.path.abspath(r"D:\SYSTEM-UNDER-PRESSURE\Claude outputs")
    target_dir = os.path.join(base_dir, sesi_dir)
    
    html_files = [f for f in os.listdir(target_dir) if f.endswith(".html") and "SHORT" in f]
    if not html_files:
        print(f"Error: No HTML file found in {target_dir}")
        sys.exit(1)
        
    html_path = os.path.join(target_dir, html_files[0])
    out_dir = os.path.join(target_dir, "renders")
    temp_dir = os.path.abspath(os.path.join(r"D:\SYSTEM-UNDER-PRESSURE\_tools", f"temp_render_{sesi_num_str}"))
    final_mp4 = os.path.join(out_dir, f"SESI_{sesi_num_str.zfill(2)}_FULL_1080x1920.mp4")
    
    os.makedirs(out_dir, exist_ok=True)
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, ignore_errors=True)
    os.makedirs(temp_dir, exist_ok=True)
    
    file_url = "file:///" + html_path.replace("\\", "/")
    
    print(f"[1/4] Launching headless browser ({sesi_dir})...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1080, "height": 1920},
            device_scale_factor=1,
            record_video_dir=temp_dir,
            record_video_size={"width": 1080, "height": 1920}
        )
        page = await context.new_page()
        await page.goto(file_url, wait_until="domcontentloaded")
        await page.wait_for_timeout(600)
        
        total_dur = await page.evaluate("""() => {
            document.body.classList.add('render-mode');
            window.dispatchEvent(new Event('resize'));
            if(window.__setBeat) window.__setBeat(0);
            if(window.__setPlaying) window.__setPlaying(true);
            if(window.__BEATS) {
                return window.__BEATS.reduce((a, b) => a + b.dur, 0);
            }
            return 155;
        }""")
        
        print(f"[2/4] Recording {total_dur:.1f}s realtime stream...")
        start_t = time.time()
        while True:
            elapsed = time.time() - start_t
            if elapsed >= total_dur + 2:
                break
            await page.wait_for_timeout(5000)
            print(f"  > Progress: {elapsed:.1f}s / {total_dur:.1f}s ({min(100, elapsed/total_dur*100):.1f}%)")
            
        print("[3/4] Finalizing recording...")
        await page.close()
        video_path = await page.video.path()
        await context.close()
        await browser.close()
        
    print(f"[4/4] Encoding to MP4: {final_mp4}...")
    subprocess.run([
        "ffmpeg", "-y",
        "-i", video_path,
        "-c:v", "libx264",
        "-crf", "14",
        "-preset", "ultrafast",
        "-pix_fmt", "yuv420p",
        final_mp4
    ], check=True)
    
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, ignore_errors=True)
        
    size_mb = os.path.getsize(final_mp4) / (1024 * 1024)
    print(f"SUCCESS: {final_mp4} ({size_mb:.2f} MB)")

if __name__ == "__main__":
    num = sys.argv[1] if len(sys.argv) > 1 else "06"
    asyncio.run(record_session(num))
