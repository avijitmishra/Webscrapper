"""
Test script to demonstrate scraping a local HTML file
"""

from scraptest import ContactScraper
import os

def test_local_file():
    """Test the scraper with a local HTML file"""
    
    scraper = ContactScraper()
    
    # Read the local HTML file
    html_file_path = 'sample_contact.html'
    
    if not os.path.exists(html_file_path):
        print(f"Error: {html_file_path} not found!")
        return
    
    with open(html_file_path, 'r', encoding='utf-8') as file:
        html_content = file.read()
    
    print("Testing Local HTML File Scraping")
    print("="*50)
    
    # Extract text from HTML
    text_content = scraper.extract_text_from_html(html_content)
    print("Extracted text content:")
    print("-" * 30)
    print(text_content)
    print("-" * 30)
    
    # Find phone numbers and emails
    phones = scraper.find_phone_numbers(text_content)
    emails = scraper.find_emails(text_content)
    
    print(f"\nFound {len(phones)} phone numbers:")
    for phone in sorted(phones):
        print(f"  - {phone}")
    
    print(f"\nFound {len(emails)} email addresses:")
    for email in sorted(emails):
        print(f"  - {email}")
    
    print("\n" + "="*50)
    print("Test completed!")

if __name__ == "__main__":
    test_local_file()