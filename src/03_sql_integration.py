# %%
import pandas as pd
import sqlite3
import os

print("Starting Phase 5: SQL Integration (Local SQLite Sandbox)...")
print("Note: For production MySQL, see `sql/schema.sql` and use `mysql.connector`. This script uses SQLite for out-of-the-box VS Code execution.")

# Paths
script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
os.chdir(script_dir)

data_path = '../data/processed/cleaned_accident_data.csv'
db_path = '../data/processed/transport_analytics_local.db'

if not os.path.exists(data_path):
    print(f"Error: {data_path} not found. Did you run Phase 2 and 3 scripts?")
    # fallback
    data_path = 'data/processed/cleaned_accident_data.csv'
    db_path = 'data/processed/transport_analytics_local.db'

# Load Cleaned Data
df = pd.read_csv(data_path)
print(f"Data Loaded: {len(df)} rows.")

# Connect to Local SQLite database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 1. Insert Data into SQLite Database
table_name = 'accident_data'
df.to_sql(table_name, conn, if_exists='replace', index=False)
print(f"Successfully seeded '{table_name}' table into SQLite database at {db_path}")

# 2. Run Example SQL Analysis Query (Same as query #2 in sql/queries.sql)
print("\n--- Testing SQL Query: High-risk time periods ---")
test_query = """
SELECT 
    Time_Category, 
    COUNT(*) as total_accidents,
    SUM([Number of Fatalities]) as total_fatalities
FROM accident_data
GROUP BY Time_Category
ORDER BY total_accidents DESC;
"""

result_df = pd.read_sql_query(test_query, conn)
print(result_df.to_string(index=False))

# Close connection
conn.close()
print("\nSQL Integration Phase complete. Database ready for analytical querying.")
# %%
