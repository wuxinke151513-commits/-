# haodf/main.py
import asyncio
import random
from loguru import logger
from playwright.async_api import async_playwright, TimeoutError as PWTimeout
from playwright_stealth import stealth_async
from common.browser import get_browser_context
from common.storage import save_doctor
from config import HEADLESS, MAX_DOCTORS_PER_RUN, START_LIST_URLS
from haodf.selectors import *
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

logger.add("haodf.log", rotation="500 MB")

async def crawl_list_page(page):
    doctors = []
    try:
        await page.wait_for_selector(DOCTOR_CARD, timeout=30000)
    except PWTimeout:
        logger.error("列表页医生卡片未加载")
        await page.screenshot(path="list_error.png")
        return doctors

    cards = await page.query_selector_all(DOCTOR_CARD)
    for card in cards[:MAX_DOCTORS_PER_RUN]:
        name = await card.query_selector(NAME)
        name_text = await name.inner_text() if name else "未知"

        title_el = await card.query_selector(TITLE)
        title = await title_el.inner_text() if title_el else ""

        hospital_el = await card.query_selector(HOSPITAL)
        hospital = await hospital_el.inner_text() if hospital_el else ""

        link_el = await card.query_selector(DETAIL_LINK)
        detail_url = await link_el.get_attribute("href") if link_el else ""
        if detail_url and not detail_url.startswith("http"):
            detail_url = "https://www.haodf.com" + detail_url

        doctors.append({
            "name": name_text.strip(),
            "title": title.strip(),
            "hospital": hospital.strip(),
            "detail_url": detail_url
        })

    return doctors

async def crawl_detail_page(page, basic_info):
    data = basic_info.copy()

    try:
        await page.wait_for_selector(".doctor-basic-info", timeout=20000)
    except PWTimeout:
        logger.warning(f"详情页加载慢: {basic_info['name']}")

    # 提取服务患者数、好评率
    patient_el = await page.query_selector(PATIENT_COUNT)
    data["patient_count"] = await patient_el.inner_text() if patient_el else "未知"

    good_el = await page.query_selector(GOOD_RATE)
    data["good_rate"] = await good_el.inner_text() if good_el else "未知"

    # 价格
    text_price_el = await page.query_selector(TEXT_PRICE)
    data["text_price"] = await text_price_el.inner_text() if text_price_el else None

    # ... 类似提取电话/视频价格

    # 医生ID（从URL提取）
    if "/doctor/" in basic_info["detail_url"]:
        data["doctor_id"] = basic_info["detail_url"].split("/doctor/")[-1].split(".")[0]

    return data

async def main():
    async with async_playwright() as p:
        browser, context = await get_browser_context(p, headless=HEADLESS)

        for start_url in START_LIST_URLS[:1]:  # 先测试一个列表页
            page = await context.new_page()
            await stealth_async(page)
            await page.goto(start_url, wait_until="networkidle", timeout=60000)

            doctors_basic = await crawl_list_page(page)
            logger.info(f"从列表页获取 {len(doctors_basic)} 个医生")

            for doc in doctors_basic:
                detail_page = await context.new_page()
                await stealth_async(detail_page)
                await detail_page.goto(doc["detail_url"], timeout=60000)

                detail_data = await crawl_detail_page(detail_page, doc)
                await save_doctor(detail_data)
                logger.success(f"保存医生: {detail_data['name']}")

                await detail_page.close()
                await asyncio.sleep(random.uniform(5, 15))  # 人类延迟

            await page.close()

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())