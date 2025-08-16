# Web Scraping Example: RC Data Extraction

A repository demonstrating typical challenges and solutions in web scraping, using Singapore's Residents' Committee (RC) data from [onepa.gov.sg/rc](https://www.onepa.gov.sg/rc)—the target website for this case study, suggested by our course mate Chee Meng.

> Note: This repository focuses on Python-based approaches (`requests`, `selenium`) and API discovery. Exploration of other browser automation tools such as [Playwright](https://playwright.dev/) is outside the scope of this repository, but may be considered in future work.

> All intermediate outputs ('step1_rc_page.html', 'step2_rc_page.html', 'www.onepa.gov.sg.har') and the final output ('rc_data.json') are saved in this repository. However, feel free to clone the repo and try it yourself!

## 🎯 Objectives

This repository illustrates the iterative nature of web scraping and demonstrates:

1. **Progressive Problem-Solving**: How to adapt when initial approaches fail
2. **Multiple Scraping Techniques**: From simple requests to browser automation to API discovery
3. **Real-World Challenges**: Dynamic content, JavaScript rendering, and anti-scraping measures
4. **Data Processing Pipeline**: Converting raw data into usable formats

## 🛠️ Technologies Demonstrated

- **Python Libraries**: `requests`, `selenium`, `beautifulsoup4`, `pandas`, `json`
- **Web Technologies**: HTML parsing, HAR file analysis, API endpoints
- **Browser Automation**: Selenium WebDriver for dynamic content
- **Data Processing**: JSON to DataFrame conversion, CSV export

## 📚 The Web Scraping Journey

### 1. Initial Attempt: Simple HTTP Request ❌

**Challenge**: Started with basic `requests` library expecting static HTML content.

**Files**: `step1_simple_request.py` - Script to make a simple HTTP request

**Problem**: The RC data was dynamically loaded via JavaScript, making it invisible to simple HTTP requests.

**Output**: The saved file `step1_rc_page.html` contains only the static HTML shell, with no RC data present.

**Learning Point**: Modern websites often use JavaScript to load content asynchronously.

### 2. Browser Automation with Selenium 🚫

**Attempt**: Used Selenium to automate a real browser and extract rendered content.

**Reality**: The website uses Incapsula (Imperva) bot protection, which detected Selenium and blocked access. Instead of the real RC data, the output was an incident page (see `step2_rc_page.html`).

**Files**:

- `step2_selenium_html.py` - Selenium script to attempt HTML capture
- `step2_rc_page.html` - Saved HTML output (shows Incapsula block/incident page)

**Trade-offs**:

- ❌ Blocked by Incapsula/Imperva bot protection (returns incident page, not data)
- ❌ Slow and resource-intensive
- ❌ Brittle (sensitive to page structure changes)
- ✅ Can sometimes handle JavaScript-rendered content (on unprotected sites)

### 3. HAR File Analysis & API Discovery 🎯

**Breakthrough**: Used browser developer tools to capture network traffic and discover the underlying API.

**How-To**:  
Open Chrome DevTools (`F12` or `Ctrl+Shift+I`), go to the **Network** tab (see screenshot below), reload the page, and look for XHR/API requests.  
Click the **Download** button (⬇️ icon) to save the HAR file.

![Chrome DevTools: Network Tab and Download Button](Developer_Tool_Network_Tab.png)

**Files**:

- `www.onepa.gov.sg.har` - Captured network requests
- `save_rc_json.py` - Direct API access script

**Key Discovery**: Found the actual API endpoint:

```
https://www.onepa.gov.sg/pacesapi/catalogs/outlets?outletMode=location&OutletType=RC
```

**Advantages**:

- ✅ Fast and efficient (direct API access)
- ✅ Structured JSON response
- ✅ More reliable than HTML parsing

## 🚀 Quick Start

### Environment Setup

#### Option 1: Conda (Recommended)

```bash
conda env create -f environment.yml
conda activate webscraping-rc-demo
```

#### Option 2: pip

Create and activate a Python virtual environment named `scrape_rc`:

**Windows:**

```bash
python -m venv scrape_rc
scrape_rc\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv scrape_rc
source scrape_rc/bin/activate
```

Then install dependencies:

```bash
pip install -r requirements.txt
```

### Running the Scripts

1. **Step 1: Naive Simple Request**

   ```bash
   python step1_simple_request.py
   ```

   (Saves output to step1_rc_page.html)

2. **Step 2: Selenium Browser Automation**

   ```bash
   python step2_selenium_html.py
   ```

   (Saves output to step2_rc_page.html)

3. **Step 3: Get data via API** (recommended):

   ```bash
   python step3_api_json.py
   ```

   (Saves output to rc_data.json)

## 📊 Data Structure

The final dataset contains RC information with fields:

- `title` - RC name
- `address` - Full address
- `postalCode` - Singapore postal code
- `phone` - Contact number
- `lat`, `lng` - Coordinates
- `url` - Detail page URL

## 🎓 Key Learning Points

### 1. **Start Simple, Iterate Complex**

Begin with basic requests; escalate to browser automation only when necessary.

### 2. **Anti-Bot Detection is a Major Challenge**

Selenium and other browser automation tools are frequently blocked by modern anti-bot systems, especially on government and high-value sites.

### 3. **Investigate Network Traffic and Discover APIs**

Modern web scraping often requires finding API endpoints rather than parsing HTML. HAR files and browser dev tools are essential for this.

### 4. **HAR Files are Goldmines**

Browser developer tools capture all network requests, revealing hidden APIs.

### 5. **Data Pipeline Thinking**

Raw scraped data usually needs cleaning and transformation for analysis.

### 6. **Error Handling is Crucial**

Real-world scraping must handle network failures, rate limiting, and structure changes.

## 🔍 Tools and Techniques Demonstrated

| Technique          | Tool             | Use Case                      | Pros                 | Cons                                                 |
| ------------------ | ---------------- | ----------------------------- | -------------------- | ---------------------------------------------------- |
| HTTP Requests      | `requests`       | Static content                | Fast, simple         | Can't handle JS                                      |
| Browser Automation | `selenium`       | Dynamic content (unprotected) | Handles JS           | **Blocked by anti-bot detection on protected sites** |
| HAR Analysis       | Browser DevTools | API discovery                 | Finds real endpoints | Manual process                                       |
| Data Processing    | `pandas`         | Structure data                | Powerful analysis    | Memory intensive                                     |

## 📝 Best Practices Illustrated

1. **Respectful Scraping**: Include proper headers, respect robots.txt
2. **Error Handling**: Graceful failure and informative error messages
3. **Data Validation**: Check data structure before processing
4. **Documentation**: Clear comments and specifications
5. **Reproducibility**: Consistent file naming and structure

## 🎯 Challenges for Further Learning

1. **Rate Limiting**: Implement delays and retry logic
2. **Authentication**: Handle login-required endpoints
3. **Pagination**: Extract data across multiple pages
4. **Data Quality**: Implement validation and cleaning
5. **Monitoring**: Detect when scraping breaks due to site changes

## 📂 File Structure

```
├── README.md                    # Project overview and instructions
├── requirements.txt             # Python dependencies (pip)
├── environment.yml              # Conda environment specification
├── rc_data.json                 # Raw API response data
├── step1_simple_request.py      # Naive HTTP request script
├── step1_rc_page.html           # Static HTML from naive request
├── step2_selenium_html.py       # Selenium browser automation script
├── step2_rc_page.html           # HTML output from Selenium (blocked)
├── step3_api_json.py            # API-based data extraction script
├── www.onepa.gov.sg.har         # Network traffic capture (HAR)
├── Developer_Tool_Network_Tab.png # Screenshot: DevTools Network tab
```

## ⚖️ Legal and Ethical Considerations

- Always check `robots.txt` and terms of service
- Respect rate limits and server resources
- Use data responsibly and ethically
- Consider reaching out to data owners for official access

---

_This repository serves as a practical guide to the iterative, problem-solving nature of web scraping. Each failed attempt teaches valuable lessons that lead to better solutions._
