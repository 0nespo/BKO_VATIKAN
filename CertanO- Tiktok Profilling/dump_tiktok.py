import asyncio
import json
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

async def dump_data():
    with open('url.txt', 'r', encoding='utf-8') as f:
        url = f.read().strip()
    
    print(f"Fetching {url} using Playwright...")
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
            )
            page = await context.new_page()
            await page.goto(url, wait_until="networkidle")
            # Wait a bit to ensure the rehydration script is fully loaded
            await page.wait_for_timeout(3000) 
            
            html = await page.content()
            await browser.close()
            
        soup = BeautifulSoup(html, 'html.parser')
        script = soup.find('script', id='__UNIVERSAL_DATA_FOR_REHYDRATION__')
        
        username = url.rstrip('/').split('@')[-1].split('?')[0]
        import os
        os.makedirs(username, exist_ok=True)
        if script:
            data = json.loads(script.string)
            with open(f'{username}/tiktok_dump.json', 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2)
            print(f"Successfully dumped to {username}/tiktok_dump.json")
        else:
            print("Error: __UNIVERSAL_DATA_FOR_REHYDRATION__ script not found in the page source. TikTok might be blocking the request.")
    except Exception as e:
        print(f"Error during Playwright execution: {e}")

if __name__ == "__main__":
    asyncio.run(dump_data())
