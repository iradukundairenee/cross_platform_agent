from .base_agent import BaseAgent
from automation.browser import Browser

class GmailAgent(BaseAgent):
    def __init__(self, browser: Browser):
        self.browser = browser

    async def send_email(self, to: str, subject: str, body: str) -> None:
        # Create a new page from the browser
        page = await self.browser.new_page("https://mail.google.com")
        
        # Wait for page to load and click compose
        await page.wait_for_selector("div[role='button'][gh='cm']")
        await page.click("div[role='button'][gh='cm']")
        
        # Fill in email details
        await page.fill("textarea[name='to']", to)
        await page.fill("input[name='subjectbox']", subject)
        await page.fill("div[aria-label='Message Body']", body)
        await page.click("div[aria-label*='Send']")
        