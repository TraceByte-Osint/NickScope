# 🔍 NickScope v3.0

**NickScope** is a fast, lightweight Python OSINT reconnaissance tool designed to check username availability and discover social media profiles across major platforms. 

Powered by a **hybrid engine** combining **Playwright** (headless browser for JavaScript-heavy platforms) and **Cloudscraper** (fast HTTP requests with anti-bot bypass), NickScope minimizes false positives and includes an automated Google Dorks & browser search fallback.

---

## ✨ Features

* **Hybrid Checking Engine:**
  * **Playwright (Headless Chromium):** Accurately parses dynamic JavaScript pages like **Facebook** and **TikTok** without false positives.
  * **Cloudscraper:** Fast verification for **YouTube**, **Reddit** (via JSON API), and **GitHub**.
* **Optional Facebook Session Support (`login_fb.py`):** Save your Facebook session cookies locally (`fb_state.json`) to bypass login walls and inspect profiles directly.
* **Automated Google Dorks:** Automatically runs targeted `site:` queries for **Instagram**, **X (Twitter)**, **VK**, and global web search.
* **Deep Browser Search Fallback:** If initial checks don't match, press `n` to launch internal platform searches across 9+ websites.
* **Cross-Platform CLI:** Clean ANSI-colored terminal interface with smooth typewriter animations for Linux (Debian/Kali/Ubuntu) and Windows.

---

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd NickScope
   ```

2. **Create and activate a virtual environment (Recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```

---

## 🚀 Usage

### Standard Mode
Run the main reconnaissance script and enter the target username:
```bash
python3 main.py
```

### Optional: Facebook Session Setup (Recommended for Facebook checks)
Because Facebook restricts unauthenticated requests behind a login wall, you can save a session once to enable direct profile checks:
1. Run the authentication helper:
   ```bash
   python3 login_fb.py
   ```
2. Log in to Facebook in the opened browser window *(Tip: use a secondary/research account for OSINT tasks)*.
3. Press **Enter** in your terminal to save the session to `fb_state.json`.
4. Run `python3 main.py` as usual — NickScope will automatically detect and load `fb_state.json`.

*(Note: `fb_state.json` is listed in `.gitignore` so your personal session cookies are never uploaded to GitHub).*

---

## 📦 Requirements

Make sure your `requirements.txt` contains:
```text
cloudscraper
playwright
```

---

## ⚠️ Disclaimer

This tool is created for **educational purposes and authorized OSINT research only**. The author (**TraceByte**) is not responsible for any misuse or violation of platform Terms of Service. Always respect privacy laws and platform guidelines.
