from .base_agent import BaseAgent
from automation.browser import Browser

class OutlookAgent(BaseAgent):
    def __init__(self, browser: Browser):
        self.browser = browser

    async def send_email(self, to: str, subject: str, body: str) -> None:
        page = await self.browser.new_page("https://outlook.office.com/mail")
        await page.click("button[aria-label='New mail']")
        await page.fill("input[aria-label='To']", to)
        await page.fill("input[placeholder='Add a subject']", subject)
        await page.fill("div[aria-label='Message body']", body)
        await page.click("button[aria-label='Send']")
