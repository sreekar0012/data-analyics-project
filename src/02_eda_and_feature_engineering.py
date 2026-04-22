# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as plt_sns
import seaborn as sns
import os
import warnings

warnings.filterwarnings('ignore')

# Provide aesthetic styling
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'figure.autolayout': True})

print("Starting Phase 3 & 4: Exploratory Data Analysis & Feature Engineering...")

# %%
# Load the cleaned dataset
script_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
os.chdir(script_dir)

data_path = '../data/processed/cleaned_accident_data.csv'
if not os.path.exists(data_path):
    data_path = 'data/processed/cleaned_accident_data.csv'

df = pd.read_csv(data_path)
print(f"Data Loaded. Shape: {df.shape}")

# ==========================================
# PHASE 4: FEATURE ENGINEERING
# ==========================================
# %%
print("Creating New Features...")

# 1. Age Group (Young, Adult, Senior)
def categorize_age(age):
    if pd.isna(age):
        return 'Unknown'
    age = int(age)
    if age < 25:
        return 'Young'
    elif age <= 60:
        return 'Adult'
    else:
        return 'Senior'

df['Age_Group'] = df['Driver Age'].apply(categorize_age)

# 2. Time Category (Morning, Afternoon, Night)
def categorize_time(hour):
    if pd.isna(hour):
        return 'Unknown'
    h = int(hour)
    if 5 <= h < 12:
        return 'Morning'
    elif 12 <= h < 18:
        return 'Afternoon'
    elif 18 <= h <= 23:
        return 'Evening'
    else:
        return 'Night'

df['Time_Category'] = df['Hour'].apply(categorize_time)

# 3. Severity Score
# Convert 'Accident Severity' text into a numerical scale (Minor=1, Serious=3, Fatal=5)
severity_mapping = {
    'MINOR': 1,
    'SLIGHT': 1,
    'SERIOUS': 3,
    'MODERATE': 3,
    'FATAL': 5,
    'UNKNOWN': 0
}
df['Severity_Score'] = df['Accident Severity'].map(severity_mapping).fillna(0).astype(int)

# Save the dataset with new features to processed data
df.to_csv(data_path, index=False)
print("Features created and saved successfully.")


# ==========================================
# PHASE 3: EXPLORATORY DATA ANALYSIS (EDA)
# ==========================================
# Note: Executing these blocks in VS Code will render the plots interactively
# %%
# 1. Accidents by City and State
plt.figure(figsize=(12, 6))
top_cities = df['City Name'].value_counts().head(10)
sns.barplot(x=top_cities.index, y=top_cities.values, palette='viridis')
plt.title('Top 10 Cities by Accident Frequency')
plt.xlabel('City Name')
plt.ylabel('Number of Accidents')
plt.xticks(rotation=45)
plt.show()

# %%
# 2. Accidents by Time Category
plt.figure(figsize=(8, 5))
time_counts = df['Time_Category'].value_counts()
sns.barplot(x=time_counts.index, y=time_counts.values, palette='magma')
plt.title('Accidents by Time of Day')
plt.xlabel('Time Category')
plt.ylabel('Count')
plt.show()

# %%
# 3. Severity Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Accident Severity', order=df['Accident Severity'].value_counts().index, palette='crest')
plt.title('Distribution of Accident Severity')
plt.xlabel('Severity Level')
plt.ylabel('Count')
plt.show()

# %%
# 4. Impact of Weather Conditions
plt.figure(figsize=(10, 6))
weather_counts = df['Weather Conditions'].value_counts().head(8)
sns.barplot(x=weather_counts.values, y=weather_counts.index, palette='rocket')
plt.title('Accidents by Weather Conditions')
plt.xlabel('Number of Accidents')
plt.ylabel('Weather Condition')
plt.show()

# %%
# 5. Vehicle Type vs Accident Frequency
plt.figure(figsize=(12, 6))
vehicle_counts = df['Vehicle Type Involved'].value_counts().head(10)
sns.barplot(x=vehicle_counts.index, y=vehicle_counts.values, palette='cubehelix')
plt.title('Top 10 Vehicle Types in Accidents')
plt.xlabel('Vehicle Type')
plt.ylabel('Frequency')
plt.xticks(rotation=45)
plt.show()

# %%
# 6. Alcohol Involvement vs Severity
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Alcohol Involvement', hue='Accident Severity', palette='Set2')
plt.title('Alcohol Involvement vs Accident Severity')
plt.xlabel('Alcohol Involvement')
plt.ylabel('Count')
plt.legend(title='Severity')
plt.show()

# %%
# 7. Driver Age Group vs Accident Severity
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Accident Severity', y='Driver Age', palette='pastel')
plt.title('Driver Age Distribution across Accident Severity')
plt.xlabel('Severity')
plt.ylabel('Age')
plt.show()

# %%
# 8. Fatalities Trend Over Years
plt.figure(figsize=(10, 5))
yearly_fatalities = df.groupby('Year')['Number of Fatalities'].sum().reset_index()
sns.lineplot(data=yearly_fatalities, x='Year', y='Number of Fatalities', marker='o', linewidth=2, color='red')
plt.title('Trend of Total Fatalities over Years')
plt.xlabel('Year')
plt.ylabel('Total Fatalities')
plt.xticks(yearly_fatalities['Year'].astype(int))
plt.grid(True)
plt.show()

print("\nEDA and Feature Engineering complete!")
