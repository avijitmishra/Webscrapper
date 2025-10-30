"""
Interactive Contact Scraper
Allows users to input URLs and get immediate results
"""

from scraptest import ContactScraper

def interactive_scraper():
    """Interactive mode for the contact scraper"""
    
    scraper = ContactScraper()
    
    print("=" * 60)
    print("         INTERACTIVE CONTACT SCRAPER")
    print("=" * 60)
    print("This tool will extract phone numbers and email addresses")
    print("from websites you specify.")
    print("\nSupported formats:")
    print("- Phone: (555) 123-4567, +1-555-123-4567, 555.123.4567")
    print("- Email: user@domain.com")
    print("=" * 60)
    
    while True:
        print("\nOptions:")
        print("1. Scrape a single URL")
        print("2. Scrape multiple URLs")
        print("3. Test with sample text")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            single_url_scrape(scraper)
        elif choice == '2':
            multiple_url_scrape(scraper)
        elif choice == '3':
            test_sample_text(scraper)
        elif choice == '4':
            print("Thank you for using the Contact Scraper!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

def single_url_scrape(scraper):
    """Scrape a single URL"""
    url = input("\nEnter the URL to scrape: ").strip()
    
    if not url:
        print("No URL provided.")
        return
    
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    
    print(f"\nScraping: {url}")
    print("-" * 40)
    
    result = scraper.scrape_url(url)
    
    if result['status'] == 'success':
        print(f"✓ Successfully scraped {url}")
        
        if result['phones']:
            print(f"\nPhone numbers found ({len(result['phones'])}):")
            for phone in sorted(result['phones']):
                print(f"  📞 {phone}")
        else:
            print("\n📞 No phone numbers found")
        
        if result['emails']:
            print(f"\nEmail addresses found ({len(result['emails'])}):")
            for email in sorted(result['emails']):
                print(f"  📧 {email}")
        else:
            print("\n📧 No email addresses found")
    else:
        print(f"✗ Failed to scrape {url}")
        print(f"Error: {result['error']}")

def multiple_url_scrape(scraper):
    """Scrape multiple URLs"""
    print("\nEnter URLs to scrape (one per line, press Enter on empty line when done):")
    
    urls = []
    while True:
        url = input().strip()
        if not url:
            break
        urls.append(url)
    
    if not urls:
        print("No URLs provided.")
        return
    
    print(f"\nScraping {len(urls)} URLs...")
    print("=" * 40)
    
    results = scraper.scrape_multiple_urls(urls, delay=1.0)
    scraper.print_summary(results)
    
    # Ask if user wants to save results
    save = input("\nSave results to file? (y/n): ").strip().lower()
    
    if save == 'y':
        filename = input("Enter filename (without extension): ").strip()
        if not filename:
            filename = "scrape_results"
        
        format_choice = input("Save as (csv/json/both): ").strip().lower()
        
        if format_choice in ['csv', 'both']:
            scraper.save_results_to_csv(results, f"{filename}.csv")
        
        if format_choice in ['json', 'both']:
            scraper.save_results_to_json(results, f"{filename}.json")

def test_sample_text(scraper):
    """Test with user-provided text"""
    print("\nEnter or paste text to search for contacts:")
    print("(Press Enter twice when done)")
    
    lines = []
    while True:
        line = input()
        if not line:
            break
        lines.append(line)
    
    text = '\n'.join(lines)
    
    if not text.strip():
        print("No text provided.")
        return
    
    print("\nSearching for contacts in provided text...")
    print("-" * 40)
    
    phones = scraper.find_phone_numbers(text)
    emails = scraper.find_emails(text)
    
    if phones:
        print(f"\nPhone numbers found ({len(phones)}):")
        for phone in sorted(phones):
            print(f"  📞 {phone}")
    else:
        print("\n📞 No phone numbers found")
    
    if emails:
        print(f"\nEmail addresses found ({len(emails)}):")
        for email in sorted(emails):
            print(f"  📧 {email}")
    else:
        print("\n📧 No email addresses found")

if __name__ == "__main__":
    try:
        interactive_scraper()
    except KeyboardInterrupt:
        print("\n\nExiting... Thank you for using the Contact Scraper!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please try again or contact support.")