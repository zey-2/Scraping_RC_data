"""
Step 1: Naive Simple Request Approach

This script demonstrates the initial attempt to scrape RC data using a simple HTTP request.
It saves the HTML output so learners can see why this approach fails on modern, JavaScript-driven websites.

Learning Points:
- Why static requests often fail for dynamic sites
- How to inspect the raw HTML output
- The importance of understanding web architecture

For comparison, see step2_selenium_html.py for the browser automation approach.
"""
import requests

URL = "https://www.onepa.gov.sg/rc"
OUTPUT_FILE = "step1_rc_page.html"

def save_html_simple_request(url: str, output_file: str):
    """
    Save HTML using a simple HTTP request (requests library).
    """
    try:
        print(f"🌐 Fetching {url} with requests...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        html = response.text
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"📄 HTML content saved to {output_file}")
        print(f"📊 Content length: {len(html)} characters")
        if len(html) < 2000:
            print("⚠️  The HTML output is very small. This likely means the real data is loaded dynamically via JavaScript.")
        else:
            print("✅ Large HTML output. Check if RC data is present.")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 This failure might be due to network issues or site changes.")

if __name__ == "__main__":
    save_html_simple_request(URL, OUTPUT_FILE)
