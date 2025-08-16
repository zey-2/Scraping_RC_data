"""
Step 2: Selenium Browser Automation Approach

Script to download and save the HTML content of https://www.onepa.gov.sg/rc

⚠️  WARNING: This script may be blocked by anti-bot detection systems!
Government websites often implement sophisticated bot detection that can
identify and block Selenium-based automation.

This script is included for educational purposes to demonstrate:
1. How Selenium browser automation works
2. Why it often fails on protected websites
3. The challenges of modern web scraping

For actual data collection, use save_rc_json.py which accesses the API directly.

Learning Points:
- Browser automation concepts
- Anti-bot detection challenges
- Why API discovery is crucial
- Selenium WebDriver configuration
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

URL = "https://www.onepa.gov.sg/rc"
OUTPUT_FILE = "step2_rc_page.html"

def save_html_selenium(url, output_file):
    """
    Attempt to save HTML using Selenium browser automation.
    
    ⚠️  Note: This may fail due to anti-bot detection systems.
    Modern websites can detect WebDriver automation and block access.
    """
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')

    # You may need to specify the path to chromedriver if not in PATH
    # service = Service('path/to/chromedriver')
    # driver = webdriver.Chrome(service=service, options=chrome_options)
    driver = webdriver.Chrome(options=chrome_options)
    try:
        print(f"🤖 Attempting to access {url} with Selenium...")
        driver.get(url)
        time.sleep(15)  # Increased wait time for dynamic content to load
        html = driver.page_source
        
        # Check if we actually got meaningful content or were blocked
        if "Access Denied" in html or "blocked" in html.lower() or len(html) < 1000:
            print("🚫 WARNING: May have been blocked by anti-bot detection!")
            print("   The page content seems incomplete or contains blocking messages.")
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"📄 HTML content saved to {output_file}")
        print(f"📊 Content length: {len(html)} characters")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 This failure might be due to:")
        print("   • Anti-bot detection systems")
        print("   • WebDriver detection")
        print("   • Missing ChromeDriver")
        print("   • Network restrictions")
        print("   • Website policy changes")
    finally:
        driver.quit()

if __name__ == "__main__":
    save_html_selenium(URL, OUTPUT_FILE)
