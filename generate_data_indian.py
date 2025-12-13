import pandas as pd
import numpy as np

# Create sample data with Indian states
np.random.seed(42)
n_samples = 2000  # More data for better accuracy

# Major Indian cities grouped by states
indian_states_cities = {
    'Maharashtra': ['Mumbai', 'Pune', 'Nagpur', 'Nashik'],
    'Delhi': ['New Delhi', 'Delhi NCR'],
    'Karnataka': ['Bengaluru', 'Mysuru', 'Hubli'],
    'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai'],
    'Telangana': ['Hyderabad', 'Warangal'],
    'West Bengal': ['Kolkata', 'Howrah', 'Durgapur'],
    'Gujarat': ['Ahmedabad', 'Surat', 'Vadodara'],
    'Rajasthan': ['Jaipur', 'Udaipur', 'Jodhpur'],
    'Uttar Pradesh': ['Lucknow', 'Kanpur', 'Varanasi'],
    'Kerala': ['Kochi', 'Thiruvananthapuram', 'Kozhikode']
}

# Flatten the list for data generation
all_locations = []
for state, cities in indian_states_cities.items():
    all_locations.extend(cities)

data = {
    'state': np.random.choice(list(indian_states_cities.keys()), n_samples),
    'city': np.random.choice(all_locations, n_samples),
    'sqft': np.random.randint(300, 5000, n_samples),  # Indian homes range
    'bhk': np.random.randint(1, 6, n_samples),
    'bathrooms': np.random.randint(1, 4, n_samples),
    'age': np.random.randint(0, 40, n_samples),  # Older properties common
    'floor': np.random.randint(1, 15, n_samples)  # Floor number
}

# Base price per sqft by city (in INR)
base_price_per_sqft = {
    'Mumbai': 25000, 'Pune': 8000, 'Nagpur': 5000, 'Nashik': 6000,
    'New Delhi': 18000, 'Delhi NCR': 12000,
    'Bengaluru': 10000, 'Mysuru': 6000, 'Hubli': 4500,
    'Chennai': 9000, 'Coimbatore': 7000, 'Madurai': 5000,
    'Hyderabad': 8500, 'Warangal': 4500,
    'Kolkata': 8000, 'Howrah': 5000, 'Durgapur': 4000,
    'Ahmedabad': 7000, 'Surat': 6500, 'Vadodara': 5500,
    'Jaipur': 6000, 'Udaipur': 5500, 'Jodhpur': 4500,
    'Lucknow': 5500, 'Kanpur': 5000, 'Varanasi': 5000,
    'Kochi': 6500, 'Thiruvananthapuram': 6000, 'Kozhikode': 5500
}

# Generate prices in INR
prices_inr = []
for i in range(n_samples):
    city = data['city'][i]
    base = base_price_per_sqft.get(city, 5000)
    
    # Calculate base price
    base_price = base * data['sqft'][i]
    
    # Add premium for BHK
    bhk_premium = 500000 * data['bhk'][i]
    
    # Add for bathrooms
    bath_premium = 200000 * data['bathrooms'][i]
    
    # Subtract for age (depreciation)
    age_depreciation = 10000 * data['age'][i]
    
    # Add premium for floor (higher floors cost more)
    floor_premium = 50000 * min(data['floor'][i], 10)
    
    # Calculate total price
    total_price = (
        base_price + 
        bhk_premium + 
        bath_premium - 
        age_depreciation + 
        floor_premium + 
        np.random.randint(-200000, 200000)  # Random variation
    )
    
    # Ensure minimum price
    prices_inr.append(max(total_price, 1000000))  # Minimum 10 lakhs

data['price_inr'] = prices_inr

df = pd.DataFrame(data)
df.to_csv('house_data_indian.csv', index=False)

print("✅ Indian House Dataset Created Successfully!")
print(f"📊 Dataset shape: {df.shape}")
print("\n📋 Sample data (first 5 rows):")
print(df.head())
print("\n🏙️ Cities included:")
print(sorted(set(df['city'])))
print(f"\n📍 Total unique cities: {len(set(df['city']))}")
print(f"🏛️ States included: {list(indian_states_cities.keys())}")

# Save the location mapping for reference
location_info = {
    'states': list(indian_states_cities.keys()),
    'cities_by_state': indian_states_cities,
    'all_cities': all_locations,
    'base_prices': base_price_per_sqft
}

import json
with open('indian_locations.json', 'w') as f:
    json.dump(location_info, f, indent=2)

print("\n📁 Location mapping saved to 'indian_locations.json'")