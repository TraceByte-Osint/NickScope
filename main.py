import os
import sys
import time
import webbrowser
import cloudscraper
from playwright.sync_api import sync_playwright
LOGO = r"""
 _   _ _      _     ____

| \ | (_) ___| | __/ ___|  ___ ___  _ __   ___
|  \| | |/ __| |/ /\___ \ / __/ _ \| '_ \ / _ \
| |\  | | (__|   <  ___) | (_| (_) | |_) |  __/
|_| \_|_|\___|_|\_\|____/ \___\___/| .__/ \___|
                                   |_| v3.0 | TraceByte
"""
print(LOGO)
inp = input("Enter nickname: ").strip()
if not inp:
    print("Nickname cannot be empty.")
    sys.exit()
facebook = f"https://facebook.com/{inp}"
tiktok = f"https://tiktok.com/@{inp}"
youtube = f"https://youtube.com/@{inp}"
reddit = f"https://reddit.com/user{inp}/about.json"
github = f"https://github.com/{inp}"
error_phrases = ["page not found", "страница не найдена", "пользователь не найден"]
error_tiktok = ["couldn't find this account"]
error_facebook = [
    "this content isn't available right now",
    "when this happens, it's usually because the owner only shared it with a small group of people, changed who can see it or it's been deleted."
]
error_reddit = [
    "this user has deleted their account.",
    "sorry, nobody on reddit goes by that name.",
    '"error": 404'
]
with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=["--disable-blink-features=AutomationControlled"]
    )
    state_file = "fb_state.json" if os.path.exists("fb_state.json") else None
    context = browser.new_context(
        storage_state=state_file,
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        locale="en-US"
    )
    page = context.new_page()
    try:
        response = page.goto(facebook, wait_until="domcontentloaded", timeout=15000)
        page.wait_for_timeout(3000)
        page_text = page.inner_text("body").lower()
        status = response.status if response else 0
        if status == 404 or any(phrase in page_text for phrase in error_facebook):
            print(f"[-] Facebook not found ({status})")
        elif "login" in page.url.lower() or "log into facebook" in page_text:
            print("[!] Facebook login required (run login_fb.py)")
        elif status == 200:
            print(f"[+] Facebook found: {facebook}")
        else:
            print(f"[?] Facebook status: {status}")
    except Exception as e:
        print(f"[!] Facebook error: {e}")
    try:
        response = page.goto(tiktok, wait_until="domcontentloaded", timeout=15000)
        page.wait_for_timeout(2500)
        page_text = page.inner_text("body").lower()
        status = response.status if response else 0
        if status == 404 or any(phrase in page_text for phrase in error_tiktok):
            print(f"[-] TikTok not found ({status})")
        elif status == 200:
            print(f"[+] TikTok found: {tiktok}")
        else:
            print(f"[?] TikTok status: {status}")
    except Exception as e:
        print(f"[!] TikTok error: {e}")
    browser.close()
scraper = cloudscraper.create_scraper(browser={"browser": "chrome", "platform": "windows", "desktop": True})
try:
    response = scraper.get(youtube, timeout=10)
    page_text = response.text.lower()

    if response.status_code in (400, 403, 429):
        print(f"[!] YouTube blocked ({response.status_code})")
    elif response.status_code == 404 or any(phrase in page_text for phrase in error_phrases):
        print(f"[-] YouTube not found ({response.status_code})")
    elif response.status_code == 200:
        print(f"[+] YouTube found: {youtube}")
    else:
        print(f"[?] YouTube status: {response.status_code}")
except Exception as e:
    print(f"[!] YouTube error: {e}")
try:
    response = scraper.get(reddit, timeout=10)
    page_text = response.text.lower()
    if response.status_code in (400, 403, 429):
        print(f"[!] Reddit blocked ({response.status_code})")
    elif response.status_code == 404 or any(phrase in page_text for phrase in error_reddit):
        print(f"[-] Reddit not found ({response.status_code})")
    elif response.status_code == 200:
        print(f"[+] Reddit found: https://reddit.com{inp}")
    else:
        print(f"[?] Reddit status: {response.status_code}")
except Exception as e:
    print(f"[!] Reddit error: {e}")
try:
    response = scraper.get(github, timeout=10)
    page_text = response.text.lower()

    if response.status_code in (400, 403, 429):
        print(f"[!] GitHub blocked ({response.status_code})")
    elif response.status_code == 404 or any(phrase in page_text for phrase in error_phrases):
        print(f"[-] GitHub not found ({response.status_code})")
    elif response.status_code == 200:
        print(f"[+] GitHub found: {github}")
    else:
        print(f"[?] GitHub status: {response.status_code}")
except Exception as e:
    print(f"[!] GitHub error: {e}")
print("[*] Opening Instagram...")
webbrowser.open(f'https://www.google.com/search?q=site:instagram.com "{inp}"')
time.sleep(3)
print("[*] Opening Twitter...")
webbrowser.open(f'https://www.google.com/search?q=site:x.com "{inp}"')
time.sleep(3)
print("[*] Opening VK...")
webbrowser.open(f'https://www.google.com/search?q=site:vk.ru "{inp}"')
time.sleep(3)
print("[*] Opening Global Search...")
webbrowser.open(f'https://www.google.com/search?q="{inp}"')
time.sleep(3)
inp2 = input("\nMatches found? (y/n): ").strip().lower()
if inp2 == "y":
    sys.exit()
elif inp2 == "n":
    print("\n[*] Running deep search...")
    print("[*] Opening Facebook...")
    webbrowser.open("https://www.facebook.com/search/top/?q=" + inp)
    time.sleep(3)
    print("[*] Opening TikTok...")
    webbrowser.open("https://www.tiktok.com/search/user?lang=en&q=" + inp)
    time.sleep(3)
    print("[*] Opening YouTube...")
    webbrowser.open("https://www.youtube.com/results?search_query=" + inp)
    time.sleep(3)
    print("[*] Opening Reddit...")
    webbrowser.open(f'https://www.google.com/search?q=site:reddit.com "{inp}"')
    time.sleep(3)
    print("[*] Opening GitHub...")
    webbrowser.open(f'https://www.google.com/search?q=site:github.com "{inp}"')
    time.sleep(3)
    print("[*] Opening Instagram...")
    webbrowser.open(f'https://www.google.com/search?q=site:instagram.com "{inp}"')
    time.sleep(3)
    print("[*] Opening Twitter...")
    webbrowser.open(f'https://www.google.com/search?q=site:x.com "{inp}"')
    time.sleep(3)
    print("[*] Opening VK...")
    webbrowser.open(f'https://www.google.com/search?q=site:vk.ru "{inp}"')
    time.sleep(3)
    print("[*] Opening Global Search...")
    webbrowser.open(f'https://www.google.com/search?q="{inp}"')
    time.sleep(3)
    input("\nPress Enter to exit...")
else:
    input("\nPress Enter to exit...")

