"""
Web Scraper Module
Scrapes emails, phone numbers, and personal information from web sources
"""

import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
import random
from fake_useragent import UserAgent
import phonenumbers
from email_validator import validate_email, EmailNotValidError
import logging
from typing import List, Dict, Set
import json

class WebScraper:
    """Main web scraper class for extracting contact information"""
    
    def __init__(self, config: Dict = None):
        """
        Initialize the scraper with configuration
        
        Args:
            config: Configuration dictionary with settings
        """
        self.config = config or {}
        self.ua = UserAgent()
        self.session = requests.Session()
        self.scraped_data = []
        self.visited_urls = set()
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('logs/scraper.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def get_headers(self) -> Dict[str, str]:
        """Generate random headers to avoid detection"""
        return {
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
    
    def fetch_page(self, url: str) -> BeautifulSoup:
        """
        Fetch a web page and return BeautifulSoup object
        
        Args:
            url: URL to fetch
            
        Returns:
            BeautifulSoup object or None if failed
        """
        if url in self.visited_urls:
            return None
            
        try:
            headers = self.get_headers()
            response = self.session.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            self.visited_urls.add(url)
            
            # Random delay to avoid rate limiting
            time.sleep(random.uniform(1, 3))
            
            return BeautifulSoup(response.content, 'lxml')
        except Exception as e:
            self.logger.error(f"Error fetching {url}: {str(e)}")
            return None
    
    def extract_emails(self, text: str, url: str = None) -> Set[str]:
        """
        Extract email addresses from text
        
        Args:
            text: Text to search for emails
            url: Optional URL for context
            
        Returns:
            Set of valid email addresses
        """
        emails = set()
        
        # Common email patterns
        patterns = [
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            r'mailto:([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,})',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                email = match if isinstance(match, str) else match[0] if match else None
                if email:
                    email = email.lower().strip()
                    # Validate email
                    try:
                        validate_email(email)
                        emails.add(email)
                    except EmailNotValidError:
                        continue
        
        return emails
    
    def extract_phone_numbers(self, text: str, region: str = 'US') -> Set[str]:
        """
        Extract phone numbers from text
        
        Args:
            text: Text to search for phone numbers
            region: Default region code for phone number parsing
            
        Returns:
            Set of formatted phone numbers
        """
        phone_numbers = set()
        
        # Common phone number patterns
        patterns = [
            r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',  # US format
            r'\+\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}',  # International
            r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}',  # Simple format
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                try:
                    # Parse and format phone number
                    parsed = phonenumbers.parse(match, region)
                    if phonenumbers.is_valid_number(parsed):
                        formatted = phonenumbers.format_number(
                            parsed, 
                            phonenumbers.PhoneNumberFormat.E164
                        )
                        phone_numbers.add(formatted)
                except:
                    # If parsing fails, add raw match
                    cleaned = re.sub(r'[^\d+]', '', match)
                    if len(cleaned) >= 10:
                        phone_numbers.add(cleaned)
        
        return phone_numbers
    
    def extract_personal_info(self, text: str, soup: BeautifulSoup = None) -> Dict:
        """
        Extract personal information from text and HTML
        
        Args:
            text: Text content
            soup: BeautifulSoup object for structured extraction
            
        Returns:
            Dictionary with extracted personal information
        """
        info = {
            'names': set(),
            'addresses': set(),
            'companies': set(),
            'job_titles': set(),
        }
        
        # Extract names (simple pattern - can be improved with NLP)
        name_patterns = [
            r'\b([A-Z][a-z]+ [A-Z][a-z]+)\b',  # First Last
            r'\b(?:Mr|Mrs|Ms|Dr)\.?\s+([A-Z][a-z]+ [A-Z][a-z]+)\b',  # Title Name
        ]
        
        for pattern in name_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                if len(match.split()) >= 2:
                    info['names'].add(match.strip())
        
        # Extract addresses (US format)
        address_pattern = r'\d+\s+[A-Za-z0-9\s,]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr|Court|Ct|Way|Circle|Cir)[\s,]+(?:[A-Za-z\s]+,\s*)?[A-Z]{2}\s+\d{5}(?:-\d{4})?'
        addresses = re.findall(address_pattern, text, re.IGNORECASE)
        info['addresses'].update(addresses)
        
        # Extract company names (common patterns)
        company_patterns = [
            r'(?:Company|Corp|Corporation|Inc|LLC|Ltd)\.?\s+([A-Z][A-Za-z0-9\s&]+)',
            r'([A-Z][A-Za-z0-9\s&]+)\s+(?:Company|Corp|Corporation|Inc|LLC|Ltd)\.?',
        ]
        
        for pattern in company_patterns:
            matches = re.findall(pattern, text)
            info['companies'].update([m.strip() for m in matches])
        
        # Extract job titles
        job_titles = ['CEO', 'CTO', 'CFO', 'Manager', 'Director', 'President', 
                     'Vice President', 'VP', 'Owner', 'Founder', 'Executive']
        for title in job_titles:
            if title.lower() in text.lower():
                info['job_titles'].add(title)
        
        # Convert sets to lists for JSON serialization
        return {k: list(v) for k, v in info.items()}
    
    def scrape_url(self, url: str, region_filter: Dict = None) -> Dict:
        """
        Scrape a single URL for contact information
        
        Args:
            url: URL to scrape
            region_filter: Dictionary with region filters (city, zip, etc.)
            
        Returns:
            Dictionary with scraped data
        """
        self.logger.info(f"Scraping: {url}")
        
        soup = self.fetch_page(url)
        if not soup:
            return None
        
        # Extract text content
        text = soup.get_text()
        
        # Extract all information
        emails = self.extract_emails(text, url)
        phones = self.extract_phone_numbers(text)
        personal_info = self.extract_personal_info(text, soup)
        
        # Apply region filter if provided
        if region_filter:
            # Filter by checking if region keywords appear in text
            region_keywords = []
            if region_filter.get('city'):
                region_keywords.append(region_filter['city'].lower())
            if region_filter.get('zip_code'):
                region_keywords.append(region_filter['zip_code'])
            if region_filter.get('state'):
                region_keywords.append(region_filter['state'].lower())
            
            # Only include if region keywords found
            if region_keywords and not any(keyword in text.lower() for keyword in region_keywords):
                self.logger.info(f"Skipping {url} - region filter not matched")
                return None
        
        result = {
            'url': url,
            'emails': list(emails),
            'phone_numbers': list(phones),
            'personal_info': personal_info,
            'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        self.scraped_data.append(result)
        return result
    
    def scrape_search_results(self, query: str, max_results: int = 50, region_filter: Dict = None) -> List[Dict]:
        """
        Scrape search results for a query
        
        Args:
            query: Search query
            max_results: Maximum number of results to scrape
            region_filter: Region filter dictionary
            
        Returns:
            List of scraped data dictionaries
        """
        # This is a placeholder - in production, you'd integrate with search APIs
        # or scrape search engines (respecting their terms of service)
        self.logger.warning("Search result scraping requires API integration or custom implementation")
        return []
    
    def save_results(self, filename: str = None, format: str = 'json'):
        """
        Save scraped results to file
        
        Args:
            filename: Output filename
            format: Output format ('json', 'csv', 'xlsx')
        """
        if not filename:
            filename = f"data/scraped_data_{time.strftime('%Y%m%d_%H%M%S')}.{format}"
        
        if format == 'json':
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.scraped_data, f, indent=2, ensure_ascii=False)
        
        elif format == 'csv':
            import pandas as pd
            # Flatten data for CSV
            rows = []
            for item in self.scraped_data:
                for email in item.get('emails', []):
                    rows.append({
                        'url': item['url'],
                        'email': email,
                        'phone': ', '.join(item.get('phone_numbers', [])),
                        'name': ', '.join(item.get('personal_info', {}).get('names', [])),
                        'company': ', '.join(item.get('personal_info', {}).get('companies', [])),
                        'scraped_at': item.get('scraped_at', '')
                    })
            
            df = pd.DataFrame(rows)
            df.to_csv(filename, index=False)
        
        elif format == 'xlsx':
            import pandas as pd
            # Similar to CSV but Excel format
            rows = []
            for item in self.scraped_data:
                for email in item.get('emails', []):
                    rows.append({
                        'url': item['url'],
                        'email': email,
                        'phone': ', '.join(item.get('phone_numbers', [])),
                        'name': ', '.join(item.get('personal_info', {}).get('names', [])),
                        'company': ', '.join(item.get('personal_info', {}).get('companies', [])),
                        'address': ', '.join(item.get('personal_info', {}).get('addresses', [])),
                        'scraped_at': item.get('scraped_at', '')
                    })
            
            df = pd.DataFrame(rows)
            df.to_excel(filename, index=False)
        
        self.logger.info(f"Results saved to {filename}")


