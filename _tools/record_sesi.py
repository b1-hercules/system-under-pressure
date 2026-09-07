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
    
    # Find HTML file in that folder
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
        shutil.rmtree(temp_dir)
    os.makedirs(temp_dir, exist_ok=True)
    
    file_url = "file:///" + html_path.replace("\\", "/")
    
    print(f"[1/4] Launching headless browser for 1080x1920 capture ({sesi_dir})...")
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(
            viewport={"width": 1080, "height": 1920},
            device_scale_factor=1,
            record_video_dir=temp_dir,
            record_video_size={"width": 1080, "height": 1920}
        )
        page = await context.new_page()
        await page.goto(file_url)
        await page.wait_for_timeout(800)
        
        # Enable render-mode & start playback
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
        
        print(f"[2/4] Recording {sesi_dir} across all beats (Total: {total_dur:.1f}s / {int(total_dur//60)}m {int(total_dur%60)}s)...")
        
        start_t = time.time()
        recorded = 0
        while recorded < total_dur + 2:
            await page.wait_for_timeout(15000)
            recorded = time.time() - start_t
            pct = min(100, (recorded / total_dur) * 100)
            print(f"  > Progress: {recorded:.1f}s / {total_dur:.1f}s ({pct:.1f}%)")
            
        print("[3/4] Recording complete. Finalizing stream...")
        await page.close()
        video_path = await page.video.path()
        await context.close()
        await browser.close()
        
        print(f"[4/4] Encoding raw capture to crisp H.264 MP4 (CRF 14)...")
        ffmpeg_cmd = [
            "ffmpeg", "-y",
            "-i", video_path,
            "-c:v", "libx264",
            "-crf", "14",
            "-preset", "medium",
            "-pix_fmt", "yuv420p",
            final_mp4
        ]
        
        res = subprocess.run(ffmpeg_cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print("FFmpeg encoding error:", res.stderr)
            sys.exit(1)
            
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
        
    size_mb = os.path.getsize(final_mp4) / (1024 * 1024)
    print(f"\n==========================================")
    print(f"SUCCESS: Full {sesi_dir} Video Rendered!")
    print(f"File: {final_mp4}")
    print(f"Size: {size_mb:.2f} MB")
    print(f"==========================================")

if __name__ == "__main__":
    num = sys.argv[1] if len(sys.argv) > 1 else "08"
    asyncio.run(record_session(num))
