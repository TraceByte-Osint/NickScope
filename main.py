import time
import webbrowser
import sys
import fake_useragent
import cloudscraper
from fake_useragent import UserAgent
import os 
os.system("")
BLUE = "\033[94m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GRAY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"
def slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.02)
    print()
LOGO = rf"""{BOLD}{BLUE}
╔══════════════════════════════════════════════════════════════════════════╗
║  {CYAN}███╗   ██╗██╗ ██████╗██╗  ██╗███████╗ ██████╗ ██████╗ ██████╗ ███████╗{BLUE}  ║
║  {CYAN}████╗  ██║██║██╔════╝██║ ██╔╝██╔════╝██╔════╝██╔═══██╗██╔══██╗██╔════╝{BLUE}  ║
║  {BLUE}██╔██╗ ██║██║██║     █████╔╝ ███████╗██║     ██║   ██║██████╔╝█████╗  {BLUE}  ║
║  {BLUE}██║╚██╗██║██║██║     ██╔═██╗ ╚════██║██║     ██║   ██║██╔═══╝ ██╔══╝  {BLUE}  ║
║  {BLUE}██║ ╚████║██║╚██████╗██║  ██╗███████║╚██████╗╚██████╔╝██║     ███████╗{BLUE}  ║
║  {BLUE}╚═╝  ╚═══╝╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝     ╚══════╝{BLUE}  ║
╠══════════════════════════════════════════════════════════════════════════╣
║  {CYAN}[ v3.0 ]{BLUE} ── {WHITE}Nickname Reconnaissance Tool {GRAY}|{CYAN} Created by TraceByte{BLUE}          ║
╚══════════════════════════════════════════════════════════════════════════╝
{RESET}"""
print(LOGO)
slow(f"{CYAN}  [!] {WHITE}Please Open WebBrowser!{RESET}")
inp = input(f"\n{BLUE}  ┌──({CYAN}NickScope{BLUE})-[{WHITE}TypeNickName{BLUE}]\n  └─{CYAN}❯ {WHITE}").strip()
print(RESET, end="")
facebook = "https://facebook.com/" + inp
tiktok = "https://www.tiktok.com/@" + inp
youtube = "https://www.youtube.com/@" + inp
reddit = "https://www.reddit.com/user/" + inp + "/about.json"
github = "https://github.com/" + inp
error_phrases = ["page not found", "страница не найдена", "пользователь не найден"]
error_tiktok = ["looking for videos? try browsing our trending creators, hashtags, and sounds.", "couldn't find this account"]
error_facebook = ["typically, this occurs either then, or when an individual shares with only a small group", "page isn't available"]
error_reddit = ["this user has deleted their account.", "sorry, nobody on reddit goes by that name.", '"error": 404']
ua = UserAgent(fallback="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
headers = {"User-Agent": ua.random}
scraper = cloudscraper.create_scraper(browser={"browser": "chrome", "platform": "windows", "desktop": True})
try:
    response = scraper.get(facebook, headers=headers, timeout=10)
    page_text = response.text.lower()
    if response.status_code == 404 or any(phrase in page_text for phrase in error_facebook):
        slow(f"{BLUE}  [-] Facebook Page not found (Status: {response.status_code}){RESET}")
    elif response.status_code == 200:
        slow(f"{BLUE}  [+] {CYAN}Facebook Page found! {facebook}...{RESET}")
    elif response.status_code == 403:
        slow(f"{BLUE}  [+] {CYAN}Facebook Access blocked by strict protection (403 Forbidden)...{RESET}")
    else:
        slow(f"{BLUE}  [+] {CYAN}Facebook Unusual status code: {RESET}{response.status_code}")
except Exception as e:
    slow(f"{BLUE}  [+] {CYAN}Facebook Connection Error..{RESET} {e}")
try:
    response = scraper.get(tiktok, headers=headers, timeout=10)
    page_text = response.text.lower()
    if response.status_code == 404 or any(phrase in page_text for phrase in error_tiktok):
        slow(f"{BLUE}  [-] Tiktok Page not found (Status: {response.status_code}){RESET}")
    elif response.status_code == 200:
        slow(f"{BLUE}  [+] {CYAN}Tiktok Page found! {tiktok}...{RESET}")
    elif response.status_code == 403:
        slow(f"{BLUE}  [+] {CYAN}Tiktok Access blocked by strict protection (403 Forbidden)...{RESET}")
    else:
        slow(f"{BLUE}  [+] {CYAN}Tiktok Unusual status code: {RESET}{response.status_code}")
except Exception as e:
    slow(f"{BLUE}  [+] {CYAN}Tiktok Connection Error..{RESET} {e}")
try:
    response = scraper.get(youtube, headers=headers, timeout=10)
    page_text = response.text.lower()
    if response.status_code == 404 or any(phrase in page_text for phrase in error_phrases):
        slow(f"{BLUE}  [-] Youtube not found (Status: {response.status_code}){RESET}")
    elif response.status_code == 200:
        slow(f"{BLUE}  [+] {CYAN}Youtube Page found! {youtube}...{RESET}")
    elif response.status_code == 403:
        slow(f"{BLUE}  [+] {CYAN}Youtube Access blocked by strict protection (403 Forbidden)...{RESET}")
    else:
        slow(f"{BLUE}  [+] {CYAN}Youtube Unusual status code: {RESET}{response.status_code}")
except Exception as e:
    slow(f"{BLUE}  [+] {CYAN}Youtube Connection Error..{RESET} {e}")
try:
    response = scraper.get(reddit, headers=headers, timeout=10)
    page_text = response.text.lower()
    if response.status_code == 404 or any(phrase in page_text for phrase in error_reddit):
        slow(f"{BLUE}  [-] Reddit Page not found (Status: {response.status_code}){RESET}")
    elif response.status_code == 200:
        slow(f"{BLUE}  [+] {CYAN}Reddit Page found! https://www.reddit.com/user/{inp}...{RESET}")
    elif response.status_code == 403:
        slow(f"{BLUE}  [+] {CYAN}Reddit Access blocked by strict protection (403 Forbidden)...{RESET}")
    else:
        slow(f"{BLUE}  [+] {CYAN}Reddit Unusual status code: {RESET}{response.status_code}")
except Exception as e:
    slow(f"{BLUE}  [+] {CYAN}Reddit Connection Error..{RESET} {e}")
try:
    response = scraper.get(github, headers=headers, timeout=10)
    page_text = response.text.lower()
    if response.status_code == 404 or any(phrase in page_text for phrase in error_phrases):
        slow(f"{BLUE}  [-] {CYAN}Github Page not found (Status: {response.status_code}){RESET}")
    elif response.status_code == 200:
        slow(f"{BLUE}  [+] {CYAN}Github Page found! {github}...{RESET}")
    elif response.status_code == 403:
        slow(f"{BLUE}  [+] {CYAN}Github Access blocked by strict protection (403 Forbidden)...{RESET}")
    else:
        slow(f"{BLUE}  [+] {CYAN}Github Unusual status code: {RESET}{response.status_code}")
except Exception as e:
    slow(f"{BLUE}  [+] {CYAN}Github Connection Error..{RESET} {e}")
slow(f"{BLUE}  [+] {CYAN}Opening Instagram...{RESET}")
webbrowser.open(f'https://www.google.com/search?q=site:instagram.com "{inp}"')
time.sleep(3)
slow(f"{BLUE}  [+] {CYAN}Opening Twitter...{RESET}")
webbrowser.open(f'https://www.google.com/search?q=site:x.com "{inp}"')
time.sleep(3)
slow(f"{BLUE}  [+] {CYAN}Opening Vk...{RESET}")
webbrowser.open(f'https://www.google.com/search?q=site:vk.ru "{inp}"')
time.sleep(3)
slow(f"{BLUE}  [+] {CYAN}Opening Global Search...{RESET}")
webbrowser.open(f'https://www.google.com/search?q="{inp}"')
time.sleep(3)
inp2 = input(f"{WHITE}  [+] Matches ? y/n: {RESET}").strip().lower()
if inp2 == "y":
    sys.exit()
elif inp2 == "n":
    slow(f"{GRAY}  ──────────────────────────────────────────────────────────{RESET}")
    slow(f"{CYAN}  [!] Running deep browser search fallback...{RESET}")
    slow(f"{BLUE}  [+] {CYAN}Opening Facebook...{RESET}")
    webbrowser.open("https://www.facebook.com/search/top/?q=" + inp)
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening TikTok...{RESET}")
    webbrowser.open("https://www.tiktok.com/search/user?lang=en&q=" + inp)
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening YouTube...{RESET}")
    webbrowser.open("https://www.youtube.com/results?search_query=" + inp)
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Reddit...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q=site:reddit.com "{inp}"')
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Github...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q=site:github.com "{inp}"')
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Instagram...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q=site:instagram.com "{inp}"')
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Twitter...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q=site:x.com "{inp}"')
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Vk...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q=site:vk.ru "{inp}"')
    time.sleep(3)
    slow(f"{BLUE}  [+] {CYAN}Opening Global Search...{RESET}")
    webbrowser.open(f'https://www.google.com/search?q="{inp}"')
    time.sleep(3)
    input(f"{BLUE}  [+] {CYAN}Press to exit...{RESET}")
else:
    input(f"{BLUE}  [+] {CYAN}Press to exit...{RESET}")
