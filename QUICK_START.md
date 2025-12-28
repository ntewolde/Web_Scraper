# Quick Start Guide

## Installation Steps

1. **Navigate to the project directory:**
   ```powershell
   cd C:\Users\nahom\VS_Code_Files\Web_Scraper
   ```

2. **Create and activate virtual environment (recommended):**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

## First Scrape

### Basic Example
```powershell
python src/main.py --urls https://example.com
```

### With Region Filter
```powershell
python src/main.py --urls https://example.com --city "New York" --state "NY"
```

### Export to CSV
```powershell
python src/main.py --urls https://example.com --format csv --output results.csv
```

## Using the Example Script

Edit `example_usage.py` and uncomment the examples you want to run:
```powershell
python example_usage.py
```

## Important Notes

⚠️ **Before scraping:**
- Ensure you have permission to scrape target websites
- Review the legal considerations in README.md
- Check robots.txt files
- Respect rate limits

⚠️ **Legal Compliance:**
- Using scraped personal information for marketing requires compliance with:
  - GDPR (EU)
  - CAN-SPAM Act (US)
  - TCPA (US)
  - CCPA (California)
  - Other applicable privacy laws

## Next Steps

1. Review `config/config.json` to customize settings
2. Read `README.md` for detailed documentation
3. Check `example_usage.py` for programmatic examples
4. Start with small test URLs before scaling up

## Troubleshooting

**Import errors?**
```powershell
pip install -r requirements.txt
```

**No results?**
- Check if the URL is accessible
- Verify region filters aren't too restrictive
- Check logs in `logs/scraper.log`

**Rate limiting?**
- Increase delays in `config/config.json`
- Reduce number of concurrent requests


