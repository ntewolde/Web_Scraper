"""
Main entry point for Web Scraper application
"""

import sys
import os
import json
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from scraper import WebScraper
from region_filter import RegionFilter

def load_config(config_path: str = 'config/config.json') -> dict:
    """Load configuration from JSON file"""
    if os.path.exists(config_path):
        with open(config_path, 'r') as f:
            return json.load(f)
    return {}

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Web Scraper for Marketing Data')
    parser.add_argument('--config', type=str, default='config/config.json',
                       help='Path to configuration file')
    parser.add_argument('--urls', type=str, nargs='+',
                       help='URLs to scrape')
    parser.add_argument('--city', type=str,
                       help='Filter by city')
    parser.add_argument('--zip', type=str,
                       help='Filter by ZIP code')
    parser.add_argument('--state', type=str,
                       help='Filter by state')
    parser.add_argument('--output', type=str,
                       help='Output filename')
    parser.add_argument('--format', type=str, choices=['json', 'csv', 'xlsx'],
                       default='json', help='Output format')
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Initialize region filter
    region_filter = RegionFilter()
    
    # Create region filter if geographic parameters provided
    region_filter_dict = None
    if args.city or args.zip or args.state:
        region_filter_dict = region_filter.get_region_filter(
            city=args.city,
            zip_code=args.zip,
            state=args.state
        )
        print(f"Region filter: {region_filter_dict}")
    
    # Initialize scraper
    scraper = WebScraper(config)
    
    # Scrape URLs if provided
    if args.urls:
        print(f"Scraping {len(args.urls)} URL(s)...")
        for url in args.urls:
            result = scraper.scrape_url(url, region_filter_dict)
            if result:
                print(f"✓ Scraped {url}")
                print(f"  - Emails: {len(result.get('emails', []))}")
                print(f"  - Phone numbers: {len(result.get('phone_numbers', []))}")
            else:
                print(f"✗ Failed to scrape {url}")
    
    # Save results
    if scraper.scraped_data:
        output_file = args.output or f"data/scraped_data_{args.format}"
        scraper.save_results(output_file, args.format)
        print(f"\n✓ Results saved to {output_file}")
        print(f"  Total records: {len(scraper.scraped_data)}")
    else:
        print("No data scraped. Provide URLs with --urls argument.")

if __name__ == '__main__':
    main()


