#!/usr/bin/env python3
"""
NearMint Catalog Seeder Utility
Author: Solo Developer
Date: 2026-06-01

This script reads TCG/sports card catalog CSV data and streams it into the 
Supabase PostgreSQL database. It utilizes chunked reading and batch upserts 
for optimal performance.
"""

import os
import sys
import csv
import argparse
import json
from psycopg2 import connect, extras
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path='.env.local')
load_dotenv()

def get_db_connection():
    """
    Establish a connection to the PostgreSQL database using environment variables.
    Supports either a full connection string or individual credentials.
    """
    connection_url = os.getenv("SUPABASE_DB_URL") or os.getenv("DATABASE_URL")
    
    if connection_url:
        print(f"Connecting to database via connection URL...")
        return connect(connection_url)
    
    # Fallback to individual components
    host = os.getenv("DB_HOST", "localhost")
    database = os.getenv("DB_NAME", "postgres")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD")
    port = os.getenv("DB_PORT", "5432")
    
    if not password:
        print("Warning: DB_PASSWORD environment variable not set.")
        
    print(f"Connecting to database {database} on {host}:{port}...")
    return connect(
        host=host,
        database=database,
        user=user,
        password=password,
        port=port
    )

def find_column(headers, possible_names):
    """
    Finds a column in headers based on a list of possible case-insensitive names.
    Returns the exact header string if found, otherwise None.
    """
    lower_possible = [p.lower().strip() for p in possible_names]
    for h in headers:
        clean_h = h.lower().replace("_", " ").replace("-", " ").strip()
        if clean_h in lower_possible:
            return h
    return None

def parse_csv_row(row, mappings, headers):
    """
    Maps CSV row fields into the database schema format.
    Dynamically captures any unmapped columns into a metadata JSON dictionary.
    """
    # Helper to retrieve value safely
    def val(field):
        header = mappings.get(field)
        return row[header].strip() if header and header in row else None

    tcgplayer_id = val('tcgplayer_id')
    name = val('name')
    set_name = val('set_name')
    card_number = val('card_number')
    rarity = val('rarity')
    image_url = val('image_url')
    
    # Fallback checks
    if not name or not set_name:
        return None
        
    # Build metadata from all other columns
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
        'metadata': json.dumps(metadata)
    }

def seed_catalog(csv_path, batch_size=1000):
    """
    Main ingestion controller. Reads CSV in chunks and executes batch upserts.
    """
    if not os.path.exists(csv_path):
        print(f"Error: CSV file not found at {csv_path}", file=sys.stderr)
        return False

    print(f"Opening catalog CSV file: {csv_path}")
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
    except Exception as e:
        print(f"Failed to connect to database: {e}", file=sys.stderr)
        return False

    try:
        with open(csv_path, mode='r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            
            if not headers:
                print("Error: CSV file has no headers.", file=sys.stderr)
                return False

            # Set up column mapping configurations (standardizing headers)
            col_mappings = {
                'tcgplayer_id': find_column(headers, ['tcgplayer id', 'tcgplayer_id', 'product id', 'product_id', 'id', 'id_number']),
                'name': find_column(headers, ['name', 'card name', 'card_name', 'title']),
                'set_name': find_column(headers, ['set name', 'set_name', 'set', 'expansion']),
                'card_number': find_column(headers, ['card number', 'card_number', 'number', 'collector_number', 'collector number']),
                'rarity': find_column(headers, ['rarity', 'rarity_name', 'card_rarity']),
                'image_url': find_column(headers, ['image url', 'image_url', 'image', 'photo_url', 'photo'])
            }

            print("Detected Column Mappings:")
            for db_col, csv_col in col_mappings.items():
                print(f"  - Database '{db_col}' -> CSV '{csv_col or 'NOT FOUND'}'")

            if not col_mappings['name'] or not col_mappings['set_name']:
                print("Error: Could not resolve 'name' or 'set_name' column mappings. Ingestion aborted.", file=sys.stderr)
                return False

            # Prepare execution SQL statement for bulk upsert
            upsert_query = """
                INSERT INTO public.master_cards (
                    name, 
                    set_name, 
                    card_number, 
                    rarity, 
                    image_url, 
                    tcgplayer_id, 
                    metadata
                ) 
                VALUES (
                    %(name)s, 
                    %(set_name)s, 
                    %(card_number)s, 
                    %(rarity)s, 
                    %(image_url)s, 
                    %(tcgplayer_id)s, 
                    %(metadata)s::jsonb
                )
                ON CONFLICT (tcgplayer_id) DO UPDATE SET
                    name = EXCLUDED.name,
                    set_name = EXCLUDED.set_name,
                    card_number = EXCLUDED.card_number,
                    rarity = EXCLUDED.rarity,
                    image_url = EXCLUDED.image_url,
                    metadata = EXCLUDED.metadata;
            """

            batch = []
            total_records = 0
            skipped_records = 0

            print("\nStarting ingestion process...")
            for idx, row in enumerate(reader):
                record = parse_csv_row(row, col_mappings, headers)
                
                # We skip rows that do not have a valid tcgplayer_id for upsert identity, or missing core fields
                if not record or not record['tcgplayer_id']:
                    skipped_records += 1
                    continue
                
                batch.append(record)
                
                if len(batch) >= batch_size:
                    extras.execute_batch(cursor, upsert_query, batch)
                    conn.commit()
                    total_records += len(batch)
                    print(f"  -> Ingested {total_records} records...")
                    batch = []

            # Ingest final trailing batch
            if batch:
                extras.execute_batch(cursor, upsert_query, batch)
                conn.commit()
                total_records += len(batch)
                print(f"  -> Ingested {total_records} records...")

            print(f"\nIngestion Complete!")
            print(f"  - Total Upserted: {total_records}")
            print(f"  - Total Skipped (Missing ID/Core fields): {skipped_records}")
            
    except Exception as e:
        conn.rollback()
        print(f"Error during catalog seeding: {e}", file=sys.stderr)
        return False
    finally:
        cursor.close()
        conn.close()
        
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed NearMint Catalog Data into PostgreSQL.")
    parser.add_argument("csv_path", help="Path to the source CSV catalog file.")
    parser.add_argument("--batch-size", type=int, default=1000, help="Ingestion batch chunk size (default: 1000).")
    
    args = parser.parse_args()
    success = seed_catalog(args.csv_path, args.batch_size)
    sys.exit(0 if success else 1)
