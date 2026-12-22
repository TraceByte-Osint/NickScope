# NickScope v3.0 🔍

A fast, lightweight Python CLI utility for checking username availability and running OSINT lookups across major social platforms.

**NickScope** combines automated HTTP checks with targeted Google Dorks and an interactive browser fallback to find accounts while bypassing basic anti-bot blocks.

## ✨ Key Capabilities

* **Automated HTTP Checks:** Runs background requests via `cloudscraper` and `fake-useragent` to verify profiles without flooding your browser with tabs.
* **Smart Status & Text Filtering:** Inspects HTTP response codes (`200`, `403`, `404`) and scans page content (including Reddit's JSON endpoint) for missing-account messages to cut down false positives.
* **Google Dork Queries:** Launches exact-match Google searches for platforms with strict anti-scraping rules.
* **Interactive Deep Search Fallback:** Prompts `Matches? y/n` after the initial scan—entering `n` opens manual browser search tabs across every platform.
* **Kali-Style Terminal UI:** Features custom ANSI colors (with native Windows CMD support) and smooth typewriter output.

## 🌐 Covered Platforms

### Automated HTTP Check + Browser Fallback:
* **Facebook** (Direct profile check + internal search)
* **TikTok** (Direct `@username` check + user search)
* **YouTube** (Direct `@username` check + channel search)
* **Reddit** (JSON metadata endpoint + Google Dork)
* **GitHub** (Direct profile check + Google Dork)

### Google Dork Tabs:
* **Instagram** (`site:instagram.com`)
* **X / Twitter** (`site:x.com`)
* **VK** (`site:vk.ru`)
* **Global Search** (Exact-match web search)

## 🚀 Setup & Usage

1. **Clone the repo:**
   ```bash
   git clone https://github.com/TraceByte-Osint/NickScope
   cd NickScope
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the script:**
   ```bash
   python main.py
   ```
   *(Use `python3 main.py` on Linux or macOS)*

4. **Type the target username** at the prompt to start the automated checks and open search tabs.

## ⚠ Disclaimer

This project is intended **strictly for educational purposes and ethical OSINT research**. The author assumes no liability for misuse of this tool.

**Created by TraceByte**
