"""
Example usage of the Contact Information Web Scraper
This script demonstrates how to use the ContactScraper class
"""

from scraptest import ContactScraper

def demo_scraper():
    """Demonstrate the scraper with example usage"""
    
    # Create scraper instance
    scraper = ContactScraper()
    
    # Example URLs - replace with actual URLs you want to scrape
    example_urls = [
        'https://httpbin.org/html',  # Test URL with HTML content
        'https://example.com',       # Simple example site
    ]
    
    print("Contact Information Web Scraper Demo")
    print("="*50)
    
    # Test individual text parsing
    sample_text = """
    Contact us at support@company.com or sales@company.com
    You can call us at (555) 123-4567 or +1-555-987-6543
    Our office number is 555.444.3333
    International: +44 20 7946 0958
    """
    
    print("\nTesting text parsing:")
    print("Sample text:", sample_text)
    
    phones = scraper.find_phone_numbers(sample_text)
    emails = scraper.find_emails(sample_text)
    
    print(f"Found phones: {phones}")
    print(f"Found emails: {emails}")
    
    print("\n" + "="*50)
    print("Testing URL scraping:")
    
    # Test URL scraping
    results = scraper.scrape_multiple_urls(example_urls, delay=0.5)
    
    # Print summary
    scraper.print_summary(results)
    
    # Save results to files
    scraper.save_results_to_csv(results, 'demo_results.csv')
    scraper.save_results_to_json(results, 'demo_results.json')
    
    print("\nDemo completed! Check demo_results.csv and demo_results.json for output.")

if __name__ == "__main__":
    demo_scraper()