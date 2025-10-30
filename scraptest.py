import requests
from bs4 import BeautifulSoup
import re
import csv
import json
from urllib.parse import urljoin, urlparse
import time
from typing import List, Dict, Set, Tuple

class ContactScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Regex patterns for phone numbers (improved accuracy)
        self.phone_patterns = [
            # US/Canada format: (123) 456-7890, 123-456-7890, 123.456.7890
            r'\b(?:\+?1[-.\s]?)?\(?([2-9][0-8][0-9])\)?[-.\s]?([2-9][0-9]{2})[-.\s]?([0-9]{4})\b',
            
            # Indian format with spaces: +91 98765 43210, 91 98765 43210
            r'\b(?:\+?91[-.\s]+)?([6-9][0-9]{4})[-.\s]+([0-9]{5})\b',
            
            # Indian format: +91-9876543210, 91-9876543210, 9876543210
            r'\b(?:\+?91[-.\s]?)?([6-9][0-9]{9})\b',
            
            # UK format: +44-1234-567890, 01234 567890
            r'\b(?:\+?44[-.\s]?)?(?:0)?([1-9][0-9]{3,4})[-.\s]?([0-9]{6,7})\b',
            
            # General international format: +country-number
            r'\b\+([1-9]\d{0,3})[-.\s]?([0-9]{4,14})\b',
            
            # US without country code but with formatting
            r'\b(?:\(?[2-9][0-9]{2}\)?[-.\s]?[2-9][0-9]{2}[-.\s]?[0-9]{4})\b',
            
            # Indian mobile without country code
            r'\b[6-9][0-9]{9}\b',
        ]
        
        # Regex pattern for email addresses
        self.email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        
    def extract_text_from_html(self, html_content: str) -> str:
        """Extract clean text from HTML content"""
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer"]):
            script.decompose()
        
        # Get text content
        text = soup.get_text()
        
        # Clean up text
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text
    
    def find_phone_numbers(self, text: str) -> Set[str]:
        """Extract phone numbers from text using improved patterns"""
        phone_numbers = set()
        
        for pattern in self.phone_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                if isinstance(match, tuple):
                    # Join tuple elements for grouped patterns
                    phone = ''.join(match)
                else:
                    phone = match
                
                # Clean and validate phone number
                phone = re.sub(r'[^\d+]', '', phone)
                
                # Validate length and format
                if self._is_valid_phone(phone):
                    # Format phone number consistently
                    formatted_phone = self._format_phone(phone)
                    if formatted_phone:
                        phone_numbers.add(formatted_phone)
        
        return phone_numbers
    
    def _is_valid_phone(self, phone: str) -> bool:
        """Validate if a phone number is likely valid"""
        # Remove country code prefix for length check
        clean_phone = phone.replace('+', '')
        
        # Check length ranges for different regions
        if len(clean_phone) < 10 or len(clean_phone) > 15:
            return False
        
        # Indian mobile numbers: should start with 6, 7, 8, or 9
        if len(clean_phone) == 10 and clean_phone[0] in '6789':
            return True
        
        # Indian with country code: +91 followed by 10 digits starting with 6-9
        if len(clean_phone) == 12 and clean_phone.startswith('91') and clean_phone[2] in '6789':
            return True
        
        # US/Canada: 10 digits, area code starting with 2-9
        if len(clean_phone) == 10 and clean_phone[0] in '23456789':
            return True
        
        # US/Canada with country code: +1 followed by 10 digits
        if len(clean_phone) == 11 and clean_phone.startswith('1') and clean_phone[1] in '23456789':
            return True
        
        # Other international numbers: reasonable length
        if 10 <= len(clean_phone) <= 15:
            return True
        
        return False
    
    def _format_phone(self, phone: str) -> str:
        """Format phone number for consistent display"""
        clean_phone = phone.replace('+', '')
        
        # Indian mobile number (10 digits starting with 6-9)
        if len(clean_phone) == 10 and clean_phone[0] in '6789':
            return f"+91-{clean_phone[:5]}-{clean_phone[5:]}"
        
        # Indian with country code (12 digits: 91 + 10 digits)
        if len(clean_phone) == 12 and clean_phone.startswith('91') and clean_phone[2] in '6789':
            return f"+91-{clean_phone[2:7]}-{clean_phone[7:]}"
        
        # US/Canada number (10 digits starting with 2-9)
        if len(clean_phone) == 10 and clean_phone[0] in '23456789':
            return f"+1-{clean_phone[:3]}-{clean_phone[3:6]}-{clean_phone[6:]}"
        
        # US/Canada with country code (11 digits: 1 + 10 digits)
        if len(clean_phone) == 11 and clean_phone.startswith('1') and clean_phone[1] in '23456789':
            return f"+1-{clean_phone[1:4]}-{clean_phone[4:7]}-{clean_phone[7:]}"
        
        # UK number patterns (10-11 digits)
        if len(clean_phone) in [10, 11] and clean_phone.startswith('44'):
            if len(clean_phone) == 12:  # +44 prefix
                return f"+44-{clean_phone[2:6]}-{clean_phone[6:]}"
            else:
                return f"+44-{clean_phone[:4]}-{clean_phone[4:]}"
        
        # Default formatting for other international numbers
        if len(clean_phone) >= 10:
            return f"+{clean_phone}"
        
        return None
    
    def find_emails(self, text: str) -> Set[str]:
        """Extract email addresses from text with improved validation"""
        emails = set()
        
        # Improved email pattern with better validation
        email_pattern = r'\b[A-Za-z0-9][A-Za-z0-9._%+-]{0,63}@[A-Za-z0-9][A-Za-z0-9.-]{0,62}\.[A-Z|a-z]{2,}\b'
        matches = re.findall(email_pattern, text, re.IGNORECASE)
        
        for email in matches:
            # Additional validation
            if self._is_valid_email(email):
                emails.add(email.lower())
        
        return emails
    
    def _is_valid_email(self, email: str) -> bool:
        """Validate email address format and common patterns"""
        # Basic format check
        if email.count('@') != 1:
            return False
        
        local, domain = email.split('@')
        
        # Check local part (before @)
        if len(local) == 0 or len(local) > 64:
            return False
        
        # Check domain part (after @)
        if len(domain) < 4 or len(domain) > 253:
            return False
        
        # Domain must have at least one dot
        if '.' not in domain:
            return False
        
        # Common invalid patterns to exclude
        invalid_patterns = [
            r'\.{2,}',  # Multiple consecutive dots
            r'^\.|\.$',  # Starting or ending with dot
            r'@\.',  # @ followed by dot
            r'\.@',  # dot followed by @
        ]
        
        for pattern in invalid_patterns:
            if re.search(pattern, email):
                return False
        
        # Common domain validation
        domain_parts = domain.split('.')
        if len(domain_parts) < 2:
            return False
        
        # Check TLD (last part)
        tld = domain_parts[-1]
        if len(tld) < 2 or not tld.isalpha():
            return False
        
        return True
    
    def scrape_url(self, url: str, timeout: int = 10) -> Dict:
        """Scrape a single URL for contact information"""
        result = {
            'url': url,
            'phones': set(),
            'emails': set(),
            'status': 'success',
            'error': None
        }
        
        try:
            print(f"Scraping: {url}")
            response = self.session.get(url, timeout=timeout)
            response.raise_for_status()
            
            # Extract text from HTML
            text_content = self.extract_text_from_html(response.text)
            
            # Find phone numbers and emails
            result['phones'] = self.find_phone_numbers(text_content)
            result['emails'] = self.find_emails(text_content)
            
        except requests.exceptions.RequestException as e:
            result['status'] = 'error'
            result['error'] = str(e)
            print(f"Error scraping {url}: {e}")
        
        return result
    
    def scrape_multiple_urls(self, urls: List[str], delay: float = 1.0) -> List[Dict]:
        """Scrape multiple URLs with delay between requests"""
        results = []
        
        for i, url in enumerate(urls):
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            
            result = self.scrape_url(url)
            results.append(result)
            
            # Add delay between requests to be respectful
            if i < len(urls) - 1:
                time.sleep(delay)
        
        return results
    
    def save_results_to_csv(self, results: List[Dict], filename: str = 'contact_results.csv'):
        """Save scraping results to CSV file"""
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['url', 'phone_numbers', 'email_addresses', 'status', 'error']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for result in results:
                writer.writerow({
                    'url': result['url'],
                    'phone_numbers': '; '.join(result['phones']),
                    'email_addresses': '; '.join(result['emails']),
                    'status': result['status'],
                    'error': result['error'] or ''
                })
        
        print(f"Results saved to {filename}")
    
    def save_results_to_json(self, results: List[Dict], filename: str = 'contact_results.json'):
        """Save scraping results to JSON file"""
        # Convert sets to lists for JSON serialization
        json_results = []
        for result in results:
            json_result = result.copy()
            json_result['phones'] = list(result['phones'])
            json_result['emails'] = list(result['emails'])
            json_results.append(json_result)
        
        with open(filename, 'w', encoding='utf-8') as jsonfile:
            json.dump(json_results, jsonfile, indent=2, ensure_ascii=False)
        
        print(f"Results saved to {filename}")
    
    def print_summary(self, results: List[Dict]):
        """Print a summary of scraping results"""
        total_urls = len(results)
        successful_scrapes = sum(1 for r in results if r['status'] == 'success')
        total_phones = sum(len(r['phones']) for r in results)
        total_emails = sum(len(r['emails']) for r in results)
        
        print("\n" + "="*50)
        print("SCRAPING SUMMARY")
        print("="*50)
        print(f"Total URLs processed: {total_urls}")
        print(f"Successful scrapes: {successful_scrapes}")
        print(f"Failed scrapes: {total_urls - successful_scrapes}")
        print(f"Total phone numbers found: {total_phones}")
        print(f"Total email addresses found: {total_emails}")
        print("="*50)
        
        # Print detailed results
        for result in results:
            print(f"\nURL: {result['url']}")
            print(f"Status: {result['status']}")
            if result['error']:
                print(f"Error: {result['error']}")
            
            if result['phones']:
                print(f"Phone numbers ({len(result['phones'])}): {', '.join(result['phones'])}")
            else:
                print("Phone numbers: None found")
            
            if result['emails']:
                print(f"Email addresses ({len(result['emails'])}): {', '.join(result['emails'])}")
            else:
                print("Email addresses: None found")
            print("-" * 40)

def main():
    """Main function to demonstrate the scraper"""
    scraper = ContactScraper()
    
    # Example URLs to scrape (replace with your target URLs)
    urls = [
        'https://example.com/contact',
        'https://example.com/about',
        # Add more URLs as needed
    ]
    
    print("Contact Information Web Scraper")
    print("="*40)
    
    # Get URLs from user input
    print("\nEnter URLs to scrape (one per line, press Enter twice when done):")
    user_urls = []
    while True:
        url = input().strip()
        if not url:
            break
        user_urls.append(url)
    
    if user_urls:
        urls = user_urls
    else:
        print("No URLs provided. Using example URLs for demonstration.")
    
    if not urls:
        print("No URLs to scrape. Exiting.")
        return
    
    # Scrape the URLs
    results = scraper.scrape_multiple_urls(urls, delay=1.0)
    
    # Print summary
    scraper.print_summary(results)
    
    # Save results
    save_format = input("\nSave results? (csv/json/both/no): ").lower().strip()
    
    if save_format in ['csv', 'both']:
        scraper.save_results_to_csv(results)
    
    if save_format in ['json', 'both']:
        scraper.save_results_to_json(results)
    
    print("\nScraping completed!")

if __name__ == "__main__":
    main()