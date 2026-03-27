import asyncio
from playwright.async_api import async_playwright
import requests

TOKEN = "8315523997:AAG-2uf6oi85Xu35NXYA4NIl43QaKclqbZI"
CHAT_ID = "8344931464"

URL = "https://zemo.co.in/#/slotBookDetail/neelkanth-valley-sports-arena/245"
TARGET_SLOT = "8:00 AM - 9:00 AM"


def send_alert(msg):
    requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        data={"chat_id": CHAT_ID, "text": msg}
    )


async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        print("🚀 Running bot...")

        while True:
            try:
                await page.goto(URL)
                await page.wait_for_timeout(2000)

                dates = await page.locator(".slotDatePicker button").all()

                for date in dates:
                    try:
                        await date.click()
                        await page.wait_for_timeout(500)

                        slots = await page.locator("button.slot-btn").all()

                        for slot in slots:
                            classes = await slot.get_attribute("class")
                            text = await slot.inner_text()

                            if classes and "bookedSlot" in classes:
                                continue

                            if TARGET_SLOT in text:
                                send_alert(f"🚨 SLOT AVAILABLE!\n{text}\n👉 {URL}")
                                await browser.close()
                                return

                    except:
                        continue

            except Exception as e:
                print("Error:", e)

            await asyncio.sleep(2)


asyncio.run(run())
