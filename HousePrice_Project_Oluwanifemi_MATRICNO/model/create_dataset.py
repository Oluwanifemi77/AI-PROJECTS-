"""
Create a synthetic house price dataset for model training
"""
import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Number of samples
n_samples = 20000

print("Creating synthetic house price dataset...")

# Generate features
data = {
    'MedInc': np.random.uniform(0.5, 15, n_samples),  # Median income in $10,000s
    'HouseAge': np.random.uniform(1, 52, n_samples),  # House age in years
    'AveRooms': np.random.uniform(3, 10, n_samples),  # Average number of rooms
    'AveBedrms': np.random.uniform(1, 5, n_samples),  # Average number of bedrooms
    'Population': np.random.uniform(100, 5000, n_samples),  # Block population
    'AveOccup': np.random.uniform(1, 6, n_samples),  # Average household size
    'Latitude': np.random.uniform(32, 42, n_samples),  # Latitude
    'Longitude': np.random.uniform(-124, -114, n_samples),  # Longitude
}

df = pd.DataFrame(data)

# Generate target variable (house price) based on features with realistic relationships
# Price increases with income, rooms, and decreases with age and overcrowding
price = (
    df['MedInc'] * 3.5 +  # Income is strongly correlated with price
    df['AveRooms'] * 0.4 +  # More rooms = higher price
    df['AveBedrms'] * 0.3 +  # More bedrooms = higher price
    -df['HouseAge'] * 0.02 +  # Older houses slightly cheaper
    -df['AveOccup'] * 0.1 +  # Higher occupancy = lower price
    df['Latitude'] * 0.05 +  # Geographic factors
    -df['Longitude'] * 0.05 +
    np.random.normal(0, 0.5, n_samples)  # Add some noise
)

# Ensure prices are positive and in reasonable range
df['MedHouseVal'] = np.clip(price, 0.5, 5.0)

# Save to CSV
df.to_csv('housing_data.csv', index=False)

print(f"✓ Dataset created: {n_samples} samples, {len(df.columns)} features")
print(f"✓ Saved to: housing_data.csv")
print(f"\nDataset preview:")
print(df.head())
print(f"\nDataset statistics:")
print(df.describe())
print(f"\nFeature names: {list(df.columns)}")
