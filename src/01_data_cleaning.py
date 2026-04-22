# %%
import pandas as pd
import numpy as np
import os
import warnings
warnings.filterwarnings('ignore')

print("Starting Phase 2: Data Cleaning...")

# %% 
# 1. Load dataset using pandas
raw_data_path = '../data/raw/accident_prediction_india.csv'

# Set current working directory to script location for relative paths to work reliably
script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
os.chdir(script_dir)

if not os.path.exists(raw_data_path):
    print(f"Error: Could not find raw data at {raw_data_path}")
    print("Executing within src folder. Adjusting path if running from root...")
    raw_data_path = 'data/raw/accident_prediction_india.csv'
    
df = pd.read_csv(raw_data_path)
print(f"Original dataset shape: {df.shape}")

# Filter exclusively to Andhra Pradesh (as requested in the project title)
# If the dataset is too small after this, we'll keep all states.
ap_only_df = df[df['State Name'] == 'Andhra Pradesh']
if len(ap_only_df) > 100:
    df = ap_only_df
    print(f"Filtered dataset to Andhra Pradesh. New shape: {df.shape}")
else:
    print("Insufficient data for purely Andhra Pradesh. Using complete national dataset but highlighting state insights.")

# %%
# 2. Handle missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Fill categorical missing values with 'Unknown'
categorical_cols = df.select_dtypes(include=['object']).columns
df[categorical_cols] = df[categorical_cols].fillna('Unknown')

# Fill numerical missing values with median
numerical_cols = df.select_dtypes(include=['int64', 'float64']).columns
df[numerical_cols] = df[numerical_cols].fillna(df[numerical_cols].median())

print("\nMissing values handled successfully.")

# %%
# 3. Remove duplicates
initial_size = len(df)
df = df.drop_duplicates()
print(f"Removed {initial_size - len(df)} duplicate rows. New shape: {df.shape}")

# %%
# 4. Standardize categorical columns (uppercase, trim)
print("\nStandardizing categorical data...")
for col in categorical_cols:
    df[col] = df[col].astype(str).str.strip().str.upper()

# %%
# 5. Convert date/time columns properly
print("Converting Datetime columns...")

# Since we have Year, Month, Day of Week, and Time of Day (e.g. 1:46)
# Let's create a proper Timestamp index or just standard strings.
# Some times may be 'UNKNOWN', so we handle errors on coercion
try:
    # Convert 'Time of Day' and pad hours
    time_series = pd.to_timedelta(df['Time of Day'].str.replace('UNKNOWN', '00:00') + ':00', errors='coerce')
    # Extract numerical hour
    df['Hour'] = time_series.dt.components['hours'].fillna(0).astype(int)
except Exception as e:
    print(f"Time conversion adjusted due to: {e}")
    df['Hour'] = 12 # Fallback mid-day

# Convert year to integer
df['Year'] = pd.to_numeric(df['Year'], errors='coerce').fillna(2023).astype(int)

# %%
# 6. Output cleaned dataset
output_dir = '../data/processed'
if not os.path.exists(output_dir):
    output_dir = 'data/processed' # fallback if in root
    os.makedirs(output_dir, exist_ok=True)

processed_file_path = os.path.join(output_dir, 'cleaned_accident_data.csv')
df.to_csv(processed_file_path, index=False)
print(f"\nData cleaning completed successfully! Cleaned dataset saved to: {processed_file_path}")
print(f"Final dataset shape: {df.shape}")

# %%
