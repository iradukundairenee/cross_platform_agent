from playwright.async_api import async_playwright

class Browser:
    def __init__(self, headless: bool = False, brave_path: str = "/usr/bin/brave-browser"):
        self.headless = headless
        self.brave_path = brave_path
        self.p = None
        self.browser = None
        self.page = None

    async def launch(self):
        self.p = await async_playwright().start()
        self.browser = await self.p.chromium.launch_persistent_context(
            executable_path=self.brave_path,
            user_data_dir="./browser_data",
            headless=self.headless,
        )
        self.page = await self.browser.new_page()
        return self.page

    async def new_page(self, url: str):
        if not self.browser:
            raise RuntimeError("Browser not launched. Call launch() first.")
        page = await self.browser.new_page()
        await page.goto(url)
        return page

    async def close(self):
        if self.browser:
            await self.browser.close()
        if self.p:
            await self.p.stop()
