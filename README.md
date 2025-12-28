# Web Scraper Application

A Python-based web scraper designed to extract contact information (emails, phone numbers, and personal information) from web sources, with support for geographic region filtering.

## ⚠️ LEGAL AND ETHICAL CONSIDERATIONS

**IMPORTANT: Before using this tool, please be aware of the following:**

1. **Legal Compliance**: Web scraping personal information for marketing purposes may violate:
   - **GDPR** (General Data Protection Regulation) in the EU
   - **CAN-SPAM Act** in the United States
   - **TCPA** (Telephone Consumer Protection Act) in the United States
   - **CCPA** (California Consumer Privacy Act) in California
   - Various state and international privacy laws

2. **Terms of Service**: Most websites prohibit scraping in their Terms of Service. Violating these terms may result in:
   - Legal action
   - IP bans
   - Account termination

3. **Ethical Use**: 
   - Only scrape publicly available information
   - Respect robots.txt files
   - Implement rate limiting
   - Obtain consent before using personal information for marketing
   - Provide opt-out mechanisms

4. **Best Practices**:
   - Use official APIs when available
   - Only scrape data you have permission to access
   - Comply with all applicable laws and regulations
   - Consider using professional data providers with proper licensing

**This tool is provided for educational and legitimate business purposes only. Users are responsible for ensuring compliance with all applicable laws and regulations.**

## Features

- **Email Extraction**: Extracts email addresses from web pages
- **Phone Number Extraction**: Finds and validates phone numbers
- **Personal Information Extraction**: Extracts names, addresses, companies, and job titles
- **Geographic Filtering**: Filter results by city, ZIP code, state, or geo-fenced regions
- **Multiple Output Formats**: Export to JSON, CSV, or Excel
- **Rate Limiting**: Built-in delays to avoid overwhelming servers
- **User-Agent Rotation**: Randomizes user agents to reduce detection

## Installation

1. **Clone or navigate to the directory:**
   ```bash
   cd C:\Users\nahom\VS_Code_Files\Web_Scraper
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Edit `config/config.json` to customize scraper behavior:

```json
{
  "scraper": {
    "delay_min": 1,
    "delay_max": 3,
    "timeout": 10
  },
  "region": {
    "default_city": "New York",
    "default_state": "NY",
    "default_zip": "10001"
  }
}
```

## Usage

### Basic Usage

Scrape a single URL:
```bash
python src/main.py --urls https://example.com
```

### Scrape Multiple URLs

```bash
python src/main.py --urls https://example1.com https://example2.com
```

### Filter by Region

Filter by city:
```bash
python src/main.py --urls https://example.com --city "New York"
```

Filter by ZIP code:
```bash
python src/main.py --urls https://example.com --zip "10001"
```

Filter by state:
```bash
python src/main.py --urls https://example.com --state "NY"
```

Combine filters:
```bash
python src/main.py --urls https://example.com --city "New York" --state "NY" --zip "10001"
```

### Specify Output Format

Save as CSV:
```bash
python src/main.py --urls https://example.com --format csv --output results.csv
```

Save as Excel:
```bash
python src/main.py --urls https://example.com --format xlsx --output results.xlsx
```

### Using Configuration File

```bash
python src/main.py --config config/config.json --urls https://example.com
```

## Programmatic Usage

You can also use the scraper in your own Python scripts:

```python
from src.scraper import WebScraper
from src.region_filter import RegionFilter

# Initialize
scraper = WebScraper()
region_filter = RegionFilter()

# Create region filter
region = region_filter.get_region_filter(city="New York", state="NY")

# Scrape URL
result = scraper.scrape_url("https://example.com", region)

# Save results
scraper.save_results("output.json", "json")
```

## Output Formats

### JSON Format
Structured data with all extracted information:
```json
{
  "url": "https://example.com",
  "emails": ["contact@example.com"],
  "phone_numbers": ["+1234567890"],
  "personal_info": {
    "names": ["John Doe"],
    "addresses": ["123 Main St, New York, NY 10001"],
    "companies": ["Example Corp"],
    "job_titles": ["CEO"]
  }
}
```

### CSV Format
Flattened data suitable for spreadsheets with one row per email found.

### Excel Format
Similar to CSV but in Excel format with better formatting.

## Project Structure

```
Web_Scraper/
├── src/
│   ├── scraper.py          # Main scraper class
│   ├── region_filter.py    # Geographic filtering
│   └── main.py             # CLI entry point
├── config/
│   └── config.json         # Configuration file
├── data/                   # Output directory
├── logs/                   # Log files
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Limitations

1. **Search Integration**: The current implementation requires you to provide URLs directly. For search-based scraping, you'll need to:
   - Integrate with search APIs (Google Custom Search, Bing Search API, etc.)
   - Implement custom search engine scraping (respecting ToS)
   - Use specialized data providers

2. **Rate Limiting**: Always respect website rate limits and robots.txt files

3. **Data Quality**: Extracted data may require manual verification and cleaning

4. **Legal Compliance**: Users must ensure compliance with all applicable laws

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. **Geocoding Errors**: The geocoding service (Nominatim) has rate limits. If you encounter errors, add delays between requests.

3. **Connection Errors**: Some websites may block scrapers. Consider:
   - Using proxies
   - Increasing delays
   - Rotating user agents (already implemented)

## License

This project is provided as-is for educational purposes. Users are responsible for ensuring legal compliance.

## Support

For issues or questions, please review the code comments and configuration options.


