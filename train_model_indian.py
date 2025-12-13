import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import pickle
import json

print("🚀 Starting Indian House Price Model Training...")

# Load dataset
df = pd.read_csv('house_data_indian.csv')
print("✅ Dataset loaded")
print(f"📊 Shape: {df.shape}")

# Load location info
with open('indian_locations.json', 'r') as f:
    location_info = json.load(f)

print(f"\n🏙️ Training on {len(location_info['all_cities'])} Indian cities")
print(f"🏛️ From {len(location_info['states'])} states")

# Encode city and state
city_le = LabelEncoder()
state_le = LabelEncoder()

df['city_encoded'] = city_le.fit_transform(df['city'])
df['state_encoded'] = state_le.fit_transform(df['state'])

# Save encoders
with open('city_encoder.pkl', 'wb') as f:
    pickle.dump(city_le, f)

with open('state_encoder.pkl', 'wb') as f:
    pickle.dump(state_le, f)

print("✅ City and State encoders saved")

# Features and target
X = df[['city_encoded', 'state_encoded', 'sqft', 'bhk', 'bathrooms', 'age', 'floor']]
y = df['price_inr']

print(f"\n🎯 Features: {X.columns.tolist()}")
print(f"🎯 Target: price_inr (INR)")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"\n📈 Training samples: {X_train.shape[0]}")
print(f"📊 Testing samples: {X_test.shape[0]}")

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Save scaler
with open('scaler_indian.pkl', 'wb') as f:
    pickle.dump(scaler, f)

print("✅ Scaler saved")

# Train model with more trees for better accuracy
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    max_depth=15,
    min_samples_split=5,
    min_samples_leaf=2,
    n_jobs=-1
)

print("\n🤖 Training Random Forest model...")
model.fit(X_train_scaled, y_train)
print("✅ Model trained")

# Evaluate
y_pred = model.predict(X_test_scaled)

print("\n📊 Model Performance (INR):")
print(f"✅ R² Score: {r2_score(y_test, y_pred):.4f}")
print(f"✅ MAE: ₹{mean_absolute_error(y_test, y_pred):,.2f}")
print(f"✅ RMSE: ₹{np.sqrt(mean_squared_error(y_test, y_pred)):,.2f}")

# Convert to lakhs for easier understanding
y_pred_lakhs = y_pred / 100000
y_test_lakhs = y_test.values / 100000
print(f"\n📊 Model Performance (Lakhs ₹):")
print(f"✅ MAE: {mean_absolute_error(y_test_lakhs, y_pred_lakhs):.2f} lakhs")
print(f"✅ RMSE: {np.sqrt(mean_squared_error(y_test_lakhs, y_pred_lakhs)):.2f} lakhs")

# Feature importance
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print("\n🎯 Feature Importance:")
for idx, row in feature_importance.iterrows():
    print(f"   {row['feature']}: {row['importance']:.3f}")

# Save model
with open('house_price_model_indian.pkl', 'wb') as f:
    pickle.dump(model, f)

print("\n✅ Model saved as 'house_price_model_indian.pkl'")

# Save location lists for the web app
app_locations = {
    'states': location_info['states'],
    'cities_by_state': location_info['cities_by_state'],
    'all_cities': location_info['all_cities']
}

with open('app_locations.json', 'w') as f:
    json.dump(app_locations, f, indent=2)

print("✅ Location data saved for web app")
print("✅ Training completed successfully!")