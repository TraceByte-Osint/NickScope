import sys
import time
import os
from playwright.sync_api import sync_playwright
def save_facebook_session():
    print("launching Browser")
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(
                channel="chrome",
                headless=False,
                args=["--disable-blink-features=AutomationControlled"]
            )
        except Exception:
            browser = p.chromium.launch(
                headless=False,
                args=["--disable-blink-features=AutomationControlled"]
            )
        context = browser.new_context(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
            locale="en-US"
        )
        page = context.new_page()
        page.goto("https://facebook.com")
        print("Please log in to your Facebook account in the opened browser window.")
        input("[+] Press ENTER here after you have successfully logged in...")
        context.storage_state(path="fb_state.json")
        print("[+] Session successfully saved to fb_state.json!")
        browser.close()
if __name__ == "__main__":
    save_facebook_session()
