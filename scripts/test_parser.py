#!/usr/bin/env python3
"""
Test Parser Logic
Validates that CSV mapping and metadata extraction are operating correctly.
"""

import csv
import json

# Extract functions from seed_catalog without importing psycopg2
def find_column(headers, possible_names):
    lower_possible = [p.lower().strip() for p in possible_names]
    for h in headers:
        clean_h = h.lower().replace("_", " ").replace("-", " ").strip()
        if clean_h in lower_possible:
            return h
    return None

def parse_csv_row(row, mappings, headers):
    def val(field):
        header = mappings.get(field)
        return row[header].strip() if header and header in row else None

    tcgplayer_id = val('tcgplayer_id')
    name = val('name')
    set_name = val('set_name')
    card_number = val('card_number')
    rarity = val('rarity')
    image_url = val('image_url')
    
    if not name or not set_name:
        return None
        
    metadata = {}
    mapped_headers = set(mappings.values())
    for h in headers:
        if h not in mapped_headers:
            metadata[h] = row[h]

    return {
        'tcgplayer_id': tcgplayer_id,
        'name': name,
        'set_name': set_name,
        'card_number': card_number,
        'rarity': rarity,
        'image_url': image_url,
        'metadata': metadata
    }

def run_test():
    csv_path = 'scripts/mock_catalog.csv'
    print(f"Reading: {csv_path}")
    with open(csv_path, mode='r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        
        col_mappings = {
            'tcgplayer_id': find_column(headers, ['tcgplayer id', 'tcgplayer_id', 'product id', 'product_id', 'id']),
            'name': find_column(headers, ['name', 'card name', 'card_name', 'title']),
            'set_name': find_column(headers, ['set name', 'set_name', 'set', 'expansion']),
            'card_number': find_column(headers, ['card number', 'card_number', 'number', 'collector_number']),
            'rarity': find_column(headers, ['rarity', 'rarity_name']),
            'image_url': find_column(headers, ['image url', 'image_url', 'image', 'photo_url'])
        }

        print("\nMappings resolved:")
        for k, v in col_mappings.items():
            print(f"  {k} -> {v}")

        print("\nParsed rows:")
        for row in reader:
            record = parse_csv_row(row, col_mappings, headers)
            print(json.dumps(record, indent=2))

if __name__ == "__main__":
    run_test()
