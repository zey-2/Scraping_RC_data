"""
Script to download and save RC information from the onePA API endpoint as JSON

This script demonstrates the optimal approach to web scraping when an API is available.
Instead of parsing HTML, we directly access the REST API that the website uses.

Learning Points:
1. How to discover APIs through browser developer tools
2. Proper request headers for API access
3. Error handling for network requests
4. Saving raw data for processing pipelines

Usage:
    python save_rc_json.py

Requirements:
    pip install requests
"""
import requests
import json
import time
from typing import Optional, Dict, Any

# API endpoint discovered through HAR file analysis
API_URL = "https://www.onepa.gov.sg/pacesapi/catalogs/outlets?outletMode=location&OutletType=RC"
OUTPUT_FILE = "rc_data.json"

def save_rc_json(api_url: str, output_file: str, max_retries: int = 3) -> bool:
    """
    Download RC data from API and save as JSON file.
    
    Args:
        api_url (str): The API endpoint URL
        output_file (str): Path to save the JSON data
        max_retries (int): Maximum number of retry attempts
        
    Returns:
        bool: True if successful, False otherwise
        
    Raises:
        requests.RequestException: For network-related errors
    """
    # Headers to mimic a real browser request
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept-Encoding": "gzip, deflate, br",
        "Referer": "https://www.onepa.gov.sg/rc",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-origin"
    }
    
    for attempt in range(max_retries):
        try:
            print(f"Attempting to fetch data (attempt {attempt + 1}/{max_retries})...")
            
            # Make the API request
            response = requests.get(api_url, headers=headers, timeout=30)
            response.raise_for_status()  # Raises an HTTPError for bad responses
            
            # Validate response content
            try:
                data = response.json()
                if not data.get('success', False):
                    print(f"API returned error: {data.get('message', 'Unknown error')}")
                    return False
                    
                # Check if we have data
                outlets = data.get('data', {}).get('outlets', [])
                if not outlets:
                    print("Warning: No RC data found in response")
                else:
                    print(f"Successfully retrieved {len(outlets)} RC records")
                    
            except json.JSONDecodeError as e:
                print(f"Invalid JSON response: {e}")
                return False
            
            # Save the data
            with open(output_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"✅ RC data successfully saved to {output_file}")
            return True
            
        except requests.exceptions.HTTPError as e:
            print(f"❌ HTTP error {e.response.status_code}: {e}")
            if e.response.status_code == 429:  # Rate limited
                wait_time = 2 ** attempt  # Exponential backoff
                print(f"Rate limited. Waiting {wait_time} seconds before retry...")
                time.sleep(wait_time)
            elif e.response.status_code >= 500:  # Server error, retry
                print("Server error, retrying...")
                time.sleep(1)
            else:  # Client error, don't retry
                return False
                
        except requests.exceptions.ConnectionError as e:
            print(f"❌ Connection error: {e}")
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
                
        except requests.exceptions.Timeout as e:
            print(f"❌ Request timeout: {e}")
            if attempt < max_retries - 1:
                print("Retrying with longer timeout...")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Request error: {e}")
            return False
            
        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            return False
    
    print(f"❌ Failed to fetch data after {max_retries} attempts")
    return False

def validate_api_response(data: Dict[Any, Any]) -> bool:
    """
    Validate the structure of the API response.
    
    Args:
        data: The JSON response from the API
        
    Returns:
        bool: True if response structure is valid
    """
    required_keys = ['success', 'data']
    if not all(key in data for key in required_keys):
        print("❌ Invalid response structure: missing required keys")
        return False
        
    if not data['success']:
        print(f"❌ API request failed: {data.get('message', 'Unknown error')}")
        return False
        
    outlets = data.get('data', {}).get('outlets', [])
    if not outlets:
        print("⚠️  Warning: No outlet data found")
        return True  # Still valid, just empty
        
    # Validate first outlet structure
    first_outlet = outlets[0]
    expected_fields = ['title', 'address', 'postalCode', 'phone', 'lat', 'lng']
    missing_fields = [field for field in expected_fields if field not in first_outlet]
    
    if missing_fields:
        print(f"⚠️  Warning: Some expected fields are missing: {missing_fields}")
    
    return True

if __name__ == "__main__":
    print("🔄 Starting RC data extraction...")
    print(f"📡 API URL: {API_URL}")
    print(f"💾 Output file: {OUTPUT_FILE}")
    print("-" * 50)
    
    success = save_rc_json(API_URL, OUTPUT_FILE)
    
    if success:
        print("🎉 Data extraction completed successfully!")
        
        # Optional: Validate the saved data
        try:
            with open(OUTPUT_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if validate_api_response(data):
                print("✅ Data validation passed")
            else:
                print("⚠️  Data validation warnings (check output above)")
        except Exception as e:
            print(f"⚠️  Could not validate saved data: {e}")
    else:
        print("💥 Data extraction failed!")
        print("\n🛠️  Troubleshooting tips:")
        print("1. Check your internet connection")
        print("2. Verify the API endpoint is still valid")
        print("3. Check if the website has changed its API")
        print("4. Try running the script again (temporary server issues)")
