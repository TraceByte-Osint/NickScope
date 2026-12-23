import sys
import time
import os
from playwright.sync_api import sync_playwright
os.system("")
BLUE = "\033[94m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"
def slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.02)
    print()
def save_facebook_session():
    slow(f"\n{BLUE}  [*] {CYAN}Launching browser for Facebook authentication...{RESET}")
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
        slow(f"{BLUE}  [!] {WHITE}Please log in to your Facebook account in the opened browser window.{RESET}")
        input(f"\n{BLUE}  [+] {CYAN}Press ENTER here after you have successfully logged in...{RESET}")
        context.storage_state(path="fb_state.json")
        slow(f"{BLUE}  [+] {CYAN}Session successfully saved to {WHITE}fb_state.json{CYAN}!{RESET}")
        browser.close()
if __name__ == "__main__":
    save_facebook_session()
