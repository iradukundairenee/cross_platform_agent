from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir="./browser_data", headless=False
    )
    page = browser.new_page()
    page.goto("https://mail.google.com")
    input("👉 Log in manually in the browser, then press Enter to close...")
    browser.close()
