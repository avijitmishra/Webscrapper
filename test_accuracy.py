#!/usr/bin/env python3
"""
Test script to verify the improved accuracy of phone number and email extraction
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scraptest import ContactScraper

def test_phone_extraction():
    """Test phone number extraction with various formats"""
    scraper = ContactScraper()
    
    test_cases = [
        "Call me at 9891897915",
        "My number is +91-9891897915",
        "Contact: +91 98918 97915",
        "Phone: (123) 456-7890",
        "Reach me at +1-555-123-4567",
        "Invalid: 123456789",  # Too short
        "Invalid: 12345678901234567",  # Too long
        "Valid Indian: 7891234567",
        "Valid US: 2125551234"
    ]
    
    print("🔍 Testing Phone Number Extraction")
    print("=" * 50)
    
    for i, text in enumerate(test_cases, 1):
        phones = scraper.find_phone_numbers(text)
        print(f"{i:2d}. Text: {text}")
        print(f"    Found: {list(phones) if phones else 'None'}")
        print()

def test_email_extraction():
    """Test email extraction with various formats"""
    scraper = ContactScraper()
    
    test_cases = [
        "Contact me at john.doe@example.com",
        "Email: test+tag@domain.co.uk",
        "Support: support@company-name.org",
        "Invalid: not-an-email",
        "Invalid: @domain.com",  # Missing local part
        "Invalid: user@",  # Missing domain
        "Invalid: user..name@domain.com",  # Double dots
        "Valid: user.name@sub.domain.com",
        "Valid: test123@test-domain.org"
    ]
    
    print("📧 Testing Email Extraction")
    print("=" * 50)
    
    for i, text in enumerate(test_cases, 1):
        emails = scraper.find_emails(text)
        print(f"{i:2d}. Text: {text}")
        print(f"    Found: {list(emails) if emails else 'None'}")
        print()

def test_combined_extraction():
    """Test extraction from combined text"""
    scraper = ContactScraper()
    
    test_text = """
    Contact Information:
    
    Primary: john.doe@company.com
    Phone: +91-9891897915
    Alt Phone: 9876543210
    Support: support@help-desk.org
    US Office: +1-555-123-4567
    
    Invalid entries:
    - 123456789 (too short)
    - invalid@email (no TLD)
    """
    
    print("🔍📧 Testing Combined Extraction")
    print("=" * 50)
    print("Test Text:")
    print(test_text)
    print("\nResults:")
    
    phones = scraper.find_phone_numbers(test_text)
    emails = scraper.find_emails(test_text)
    
    print(f"📱 Phones found ({len(phones)}):")
    for phone in sorted(phones):
        print(f"   • {phone}")
    
    print(f"\n📧 Emails found ({len(emails)}):")
    for email in sorted(emails):
        print(f"   • {email}")

if __name__ == '__main__':
    print("🧪 Contact Scraper Accuracy Test")
    print("=" * 60)
    print()
    
    test_phone_extraction()
    test_email_extraction()
    test_combined_extraction()
    
    print("\n✅ Testing completed!")