"""
House Price Prediction Model Training Script
This script trains the model and saves it for use in the web application.
"""

import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import warnings
warnings.filterwarnings('ignore')

# Set random seed for reproducibility
np.random.seed(42)

print("="*60)
print("HOUSE PRICE PREDICTION MODEL TRAINING")
print("="*60)

# Check if dataset exists, if not create it
if not os.path.exists('housing_data.csv'):
    print("\n1. Dataset not found. Creating synthetic dataset...")
    exec(open('create_dataset.py').read())
    print()

# Load dataset
print("\n1. Loading Housing dataset...")
df = pd.read_csv('housing_data.csv')
print(f"   ✓ Dataset loaded: {df.shape[0]} samples, {df.shape[1]} features")

# Separate features and target
X = df.drop('MedHouseVal', axis=1)
y = df['MedHouseVal']
feature_names = list(X.columns)
print(f"   ✓ Features: {feature_names}")

# Check for missing values
print(f"\n2. Checking data quality...")
print(f"   ✓ Missing values: {df.isnull().sum().sum()}")

# Train-test split
print(f"\n3. Splitting data (80-20)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"   ✓ Training samples: {X_train.shape[0]}")
print(f"   ✓ Testing samples: {X_test.shape[0]}")

# Feature scaling
print(f"\n4. Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print(f"   ✓ Feature scaling completed")

# Train Linear Regression
print(f"\n5. Training Linear Regression model...")
lr_model = LinearRegression()
lr_model.fit(X_train_scaled, y_train)
y_pred_lr = lr_model.predict(X_test_scaled)
lr_r2 = r2_score(y_test, y_pred_lr)
lr_rmse = np.sqrt(mean_squared_error(y_test, y_pred_lr))
print(f"   ✓ Linear Regression - R²: {lr_r2:.4f}, RMSE: ${lr_rmse:.4f}")

# Train Random Forest
print(f"\n6. Training Random Forest model...")
rf_model = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)
rf_model.fit(X_train_scaled, y_train)
y_pred_rf = rf_model.predict(X_test_scaled)
rf_r2 = r2_score(y_test, y_pred_rf)
rf_rmse = np.sqrt(mean_squared_error(y_test, y_pred_rf))
rf_mae = mean_absolute_error(y_test, y_pred_rf)
rf_mse = mean_squared_error(y_test, y_pred_rf)
print(f"   ✓ Random Forest - R²: {rf_r2:.4f}, RMSE: ${rf_rmse:.4f}")

# Select best model
if rf_r2 > lr_r2:
    best_model = rf_model
    best_model_name = "Random Forest Regressor"
    best_r2 = rf_r2
    best_rmse = rf_rmse
    best_mae = rf_mae
    best_mse = rf_mse
else:
    best_model = lr_model
    best_model_name = "Linear Regression"
    best_r2 = lr_r2
    best_rmse = lr_rmse
    best_mae = mean_absolute_error(y_test, y_pred_lr)
    best_mse = mean_squared_error(y_test, y_pred_lr)

print(f"\n7. Best Model: {best_model_name}")
print(f"   • MAE:  ${best_mae:.4f}")
print(f"   • MSE:  {best_mse:.4f}")
print(f"   • RMSE: ${best_rmse:.4f}")
print(f"   • R²:   {best_r2:.4f} ({best_r2*100:.2f}%)")

# Save model artifacts
print(f"\n8. Saving model artifacts...")
joblib.dump(best_model, 'house_price_model.pkl')
print(f"   ✓ Model saved: house_price_model.pkl")

joblib.dump(scaler, 'scaler.pkl')
print(f"   ✓ Scaler saved: scaler.pkl")

joblib.dump(feature_names, 'feature_names.pkl')
print(f"   ✓ Feature names saved: feature_names.pkl")

# Save model metadata
metadata = {
    'model_name': best_model_name,
    'features': feature_names,
    'test_r2': best_r2,
    'test_rmse': best_rmse,
    'test_mae': best_mae,
    'test_mse': best_mse,
    'n_features': len(feature_names)
}
joblib.dump(metadata, 'model_metadata.pkl')
print(f"   ✓ Metadata saved: model_metadata.pkl")

# Test reload
print(f"\n9. Testing model reload...")
loaded_model = joblib.load('house_price_model.pkl')
loaded_scaler = joblib.load('scaler.pkl')
test_pred = loaded_model.predict(loaded_scaler.transform(X_test[:1]))
print(f"   ✓ Model reload successful!")
print(f"   ✓ Sample prediction: ${test_pred[0]:.4f}")

print("\n" + "="*60)
print("MODEL TRAINING COMPLETED SUCCESSFULLY!")
print("="*60)
print(f"\nModel ready for deployment:")
print(f"  • Algorithm: {best_model_name}")
print(f"  • Performance: R² = {best_r2:.4f}, RMSE = ${best_rmse:.4f}")
print(f"  • Files generated: house_price_model.pkl, scaler.pkl, feature_names.pkl")
