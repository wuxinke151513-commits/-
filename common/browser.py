# common/browser.py
from playwright.async_api import async_playwright
from playwright_stealth import stealth_async
import random

async def get_browser_context(p, headless=False, proxy=None):
    browser = await p.chromium.launch(
        headless=headless,
        args=[
            '--disable-blink-features=AutomationControlled',
            '--no-sandbox',
            '--disable-infobars',
            '--window-size=1920,1080',
        ]
    )

    context = await browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        user_agent=random.choice([
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
            # 加更多 UA
        ]),
        locale="zh-CN",
        timezone_id="Asia/Shanghai",
        proxy=proxy,
        ignore_https_errors=True,
    )

    return browser, context