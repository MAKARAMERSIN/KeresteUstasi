"""Simge ve açılış görselini üretir: python3 -I tools/gorsel.py"""
import asyncio, os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for name,w,h,out in [('icon',1024,1024,'gorsel/ikon-1024.png'),('splash',2732,2732,'gorsel/splash-2732.png')]:
            pg=await b.new_page(viewport={'width':w,'height':h})
            await pg.goto(f'file:///tmp/{name}.html'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=out,omit_background=False); await pg.close()
        await b.close()
asyncio.run(main())
