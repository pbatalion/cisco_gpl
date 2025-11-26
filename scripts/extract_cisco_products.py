#!/usr/bin/env python3
"""
Extract Cisco product data from HTML file and generate CSV.
Extracts: Part Number, Product Description, Unit List Price
"""

import csv
import re
from bs4 import BeautifulSoup
from pathlib import Path


def clean_price(price_text):
    """Clean price text by removing commas and whitespace, return as plain decimal."""
    if not price_text:
        return ""
    # Remove commas and whitespace
    cleaned = price_text.strip().replace(",", "")
    # Validate it's a number
    try:
        float(cleaned)
        return cleaned
    except ValueError:
        return ""


def extract_products(html_file_path):
    """Extract product data from the Cisco HTML file."""
    print(f"Reading HTML file: {html_file_path}")

    with open(html_file_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    print("Parsing HTML with BeautifulSoup...")
    soup = BeautifulSoup(html_content, 'html.parser')

    products = []

    # Find all product links (part numbers)
    # Look for <a> tags that have both 'link' and 'text-bold' in their classes
    part_number_links = soup.find_all('a', class_=lambda x: x and 'link' in x and 'text-bold' in x)

    print(f"Found {len(part_number_links)} part number links")

    for link in part_number_links:
        part_number = link.get_text(strip=True)

        # Skip if part number is empty or doesn't match Cisco pattern
        if not part_number or not re.match(r'^[A-Z0-9]+-[A-Z0-9]', part_number):
            continue

        # Find the parent row (tr) containing this part number
        row = link.find_parent('tr')
        if not row:
            continue

        # Extract product description
        # The description is in a sibling div after the link's parent div
        # Structure: productName > (div with link) > sibling div with description
        description = ""

        # Find the parent div of the link (the one with d-flex class)
        link_container = link.find_parent('div', class_=lambda x: x and 'd-flex' in x)
        if link_container:
            # Get the next sibling div which contains the description
            next_sibling = link_container.find_next_sibling('div')
            if next_sibling:
                desc_text = next_sibling.get_text(strip=True)
                # Make sure it's not a legends-container or other non-description div
                if desc_text and 'legends-container' not in next_sibling.get('class', []):
                    description = desc_text

        # Extract price from the same row
        price = ""
        price_div = row.find('div', class_='text-bold list-price-text')
        if price_div:
            price = clean_price(price_div.get_text(strip=True))

        # Add to products list
        products.append({
            'part_number': part_number,
            'description': description,
            'price': price
        })

    return products


def write_csv(products, output_file):
    """Write products to CSV file."""
    print(f"\nWriting {len(products)} products to CSV: {output_file}")

    # Sort by part number
    products_sorted = sorted(products, key=lambda x: x['part_number'])

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['part_number', 'description', 'price'])

        # Write header
        writer.writerow({
            'part_number': 'Part Number',
            'description': 'Product Description',
            'price': 'Unit List Price'
        })

        # Write data
        for product in products_sorted:
            writer.writerow(product)

    print(f"✓ CSV file created successfully")


def print_summary(products):
    """Print summary statistics."""
    total = len(products)
    with_prices = sum(1 for p in products if p['price'])
    without_prices = total - with_prices
    with_desc = sum(1 for p in products if p['description'])

    print("\n" + "="*60)
    print("EXTRACTION SUMMARY")
    print("="*60)
    print(f"Total products extracted:     {total}")
    print(f"Products with prices:         {with_prices}")
    print(f"Products without prices:      {without_prices}")
    print(f"Products with descriptions:   {with_desc}")
    print("="*60)

    # Show sample products
    if products:
        print("\nSample products (first 5):")
        for i, product in enumerate(sorted(products, key=lambda x: x['part_number'])[:5], 1):
            print(f"\n{i}. {product['part_number']}")
            print(f"   Description: {product['description'][:60] if product['description'] else 'N/A'}...")
            print(f"   Price: ${product['price'] if product['price'] else 'N/A'}")


def main():
    """Main function."""
    # File paths
    html_file = Path(__file__).parent / 'cisco_gpl' / 'Cisco 1-500.html'
    output_csv = Path(__file__).parent / 'cisco_products.csv'

    # Check if HTML file exists
    if not html_file.exists():
        print(f"Error: HTML file not found at {html_file}")
        return 1

    # Extract products
    products = extract_products(html_file)

    if not products:
        print("No products found in the HTML file!")
        return 1

    # Write to CSV
    write_csv(products, output_csv)

    # Print summary
    print_summary(products)

    print(f"\n✓ Done! CSV file saved to: {output_csv}")
    return 0


if __name__ == '__main__':
    exit(main())
