import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()  # Load environment variables from .env file
AUTH_STATE_PATH = os.getenv("AUTH_STATE_PATH")
def save_sessions():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=False)
        context = browser.new_context()
        wuxia_page = context.new_page()
        wuxia_page.goto("https://www.wuxiaworld.com")
        input("Log into Wuxiaworld in the browser, then press Enter here...")

        linkedin_page = context.new_page()
        linkedin_page.goto("https://www.linkedin.com/login")
        input("Log into LinkedIn in the browser, then press Enter here...")

        context.storage_state(path=AUTH_STATE_PATH)
        print(f"Sessions successfully saved to {AUTH_STATE_PATH}")

        browser.close()

if __name__ == "__main__":
    save_sessions()