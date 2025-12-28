"""
Example usage script for Web Scraper
Demonstrates how to use the scraper programmatically
"""

from src.scraper import WebScraper
from src.region_filter import RegionFilter
import json

def example_basic_scraping():
    """Example: Basic scraping without region filter"""
    print("=== Example 1: Basic Scraping ===")
    
    scraper = WebScraper()
    
    # Scrape a URL
    url = "https://example.com"  # Replace with actual URL
    result = scraper.scrape_url(url)
    
    if result:
        print(f"Scraped: {url}")
        print(f"Emails found: {len(result.get('emails', []))}")
        print(f"Phone numbers found: {len(result.get('phone_numbers', []))}")
        print(f"Personal info: {result.get('personal_info', {})}")
    else:
        print(f"Failed to scrape {url}")
    
    # Save results
    scraper.save_results("data/example_basic.json", "json")
    print("\n")

def example_region_filtering():
    """Example: Scraping with region filter"""
    print("=== Example 2: Region Filtering ===")
    
    scraper = WebScraper()
    region_filter = RegionFilter()
    
    # Create region filter for New York, NY
    region = region_filter.get_region_filter(
        city="New York",
        state="NY",
        zip_code="10001"
    )
    
    print(f"Region filter: {json.dumps(region, indent=2)}")
    
    # Scrape with region filter
    url = "https://example.com"  # Replace with actual URL
    result = scraper.scrape_url(url, region)
    
    if result:
        print(f"Scraped: {url}")
        print(f"Results matching region filter: {len(result.get('emails', []))} emails")
    else:
        print(f"No results matching region filter for {url}")
    
    scraper.save_results("data/example_region.json", "json")
    print("\n")

def example_geo_fencing():
    """Example: Using geo-fencing"""
    print("=== Example 3: Geo-Fencing ===")
    
    region_filter = RegionFilter()
    
    # Get coordinates for a location
    coords = region_filter.get_coordinates("New York, NY")
    if coords:
        print(f"Coordinates for New York, NY: {coords}")
        
        # Create geo-fence (10 mile radius)
        geo_fence = region_filter.create_geo_fence(coords, radius_miles=10)
        print(f"Geo-fence: {json.dumps(geo_fence, indent=2)}")
        
        # Check if a point is in the fence
        test_point = (40.7128, -74.0060)  # NYC coordinates
        is_inside = region_filter.is_in_geo_fence(test_point, geo_fence)
        print(f"Point {test_point} is inside fence: {is_inside}")
    
    print("\n")

def example_multiple_urls():
    """Example: Scraping multiple URLs"""
    print("=== Example 4: Multiple URLs ===")
    
    scraper = WebScraper()
    
    urls = [
        "https://example.com",
        "https://example.org",
        # Add more URLs here
    ]
    
    print(f"Scraping {len(urls)} URLs...")
    
    for url in urls:
        result = scraper.scrape_url(url)
        if result:
            print(f"✓ {url}: {len(result.get('emails', []))} emails found")
        else:
            print(f"✗ {url}: Failed")
    
    # Save all results
    scraper.save_results("data/example_multiple.json", "json")
    print(f"\nTotal records: {len(scraper.scraped_data)}")
    print("\n")

def example_export_formats():
    """Example: Exporting in different formats"""
    print("=== Example 5: Export Formats ===")
    
    scraper = WebScraper()
    
    # Scrape some data
    url = "https://example.com"  # Replace with actual URL
    scraper.scrape_url(url)
    
    # Export to different formats
    scraper.save_results("data/example_export.json", "json")
    scraper.save_results("data/example_export.csv", "csv")
    scraper.save_results("data/example_export.xlsx", "xlsx")
    
    print("Exported to JSON, CSV, and Excel formats")
    print("\n")

if __name__ == "__main__":
    print("Web Scraper - Example Usage\n")
    print("=" * 50)
    print("\n⚠️  NOTE: Replace example URLs with actual URLs you want to scrape")
    print("⚠️  Ensure you have permission to scrape the target websites")
    print("⚠️  Review legal considerations in README.md\n")
    print("=" * 50)
    print("\n")
    
    # Uncomment the examples you want to run:
    # example_basic_scraping()
    # example_region_filtering()
    # example_geo_fencing()
    # example_multiple_urls()
    # example_export_formats()
    
    print("Examples are ready. Uncomment the function calls above to run them.")


