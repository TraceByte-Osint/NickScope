import time
import webbrowser
import sys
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

time.sleep(0.1)
slow(f"{CYAN}  [!] {WHITE}Please Open WebBrowser!{RESET}")

inp = input(f"\n{BLUE}  ┌──({CYAN}NickScope{BLUE})-[{WHITE}TypeNickName{BLUE}]\n  └─{CYAN}❯ {WHITE}")
print(RESET, end="")

slow(f"{GRAY}  ──────────────────────────────────────────────────────────{RESET}")

slow(f"{BLUE}  [+] {CYAN}Opening Facebook...{RESET}")
webbrowser.open(f"https://www.facebook.com/search/top/?q={inp}")
time.sleep(3)

slow(f"{BLUE}  [+] {CYAN}Opening TikTok...{RESET}")
webbrowser.open(f"https://www.tiktok.com/search/user?lang=en&q={inp} &t=1797695768035")
time.sleep(3)

slow(f"{BLUE}  [+] {CYAN}Opening YouTube...{RESET}")
webbrowser.open(f"https://www.youtube.com/results?search_query={inp}")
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
