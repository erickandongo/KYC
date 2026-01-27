"""
Script to view SQLite database tables in a tabular format.
Usage: python view_tables.py [table_name]
If no table_name is provided, lists all tables.
"""
import sqlite3
import sys
from pathlib import Path
from tabulate import tabulate

# Get database path
DB_PATH = Path(__file__).parent / "kyc.db"

if not DB_PATH.exists():
    print(f"Error: Database file not found at {DB_PATH}")
    sys.exit(1)

try:
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row  # This allows column access by name
    cursor = conn.cursor()
    
    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
    tables = [row[0] for row in cursor.fetchall()]
    
    if not tables:
        print("No tables found in the database.")
        sys.exit(0)
    
    # If table name provided, show that table
    if len(sys.argv) > 1:
        table_name = sys.argv[1]
        if table_name not in tables:
            print(f"Error: Table '{table_name}' not found.")
            print(f"Available tables: {', '.join(tables)}")
            sys.exit(1)
        
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()
        
        if rows:
            # Get column names
            columns = [description[0] for description in cursor.description]
            # Convert rows to list of lists
            data = [list(row) for row in rows]
            print(f"\nTable: {table_name}")
            print("=" * 80)
            print(tabulate(data, headers=columns, tablefmt="grid"))
            print(f"\nTotal rows: {len(rows)}")
        else:
            print(f"Table '{table_name}' is empty.")
    else:
        # Show all tables
        print("Available tables in database:")
        print("=" * 80)
        for table in tables:
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            count = cursor.fetchone()[0]
            print(f"  - {table} ({count} rows)")
        
        print("\nTo view a specific table, run:")
        print(f"  python view_tables.py <table_name>")
        print(f"\nExample: python view_tables.py clients")
    
    conn.close()
    
except sqlite3.Error as e:
    print(f"Database error: {e}")
    sys.exit(1)
except ImportError:
    print("Error: 'tabulate' package not found.")
    print("Install it with: pip install tabulate")
    sys.exit(1)
