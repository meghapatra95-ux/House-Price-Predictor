from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)

# Indian states and cities data
INDIAN_STATES = ['Maharashtra', 'Delhi', 'Karnataka', 'Tamil Nadu', 'Telangana', 
                 'West Bengal', 'Gujarat', 'Rajasthan', 'Uttar Pradesh', 'Kerala']

CITIES_BY_STATE = {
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

# Base prices per sqft in INR
BASE_PRICES = {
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

# Page data
site_info = {
    'site_name': 'Indian House Price Predictor',
    'tagline': 'Accurate Property Price Estimation Across India',
    'contact_email': 'info@housepricepredictor.com',
    'contact_phone': '+91 9876543210',
    'address': '123 Tech Park, Bangalore, Karnataka - 560001'
}

@app.route('/')
def home():
    """Home page"""
    return render_template('home.html', 
                         site_info=site_info,
                         page_title='Home - Indian House Price Predictor')

@app.route('/predictor')
def predictor():
    """Price prediction page"""
    return render_template('predictor.html', 
                         states=INDIAN_STATES,
                         site_info=site_info,
                         page_title='Price Predictor - Get Instant Estimates')

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html', 
                         site_info=site_info,
                         page_title='About Us - Our Mission & Vision')

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html', 
                         site_info=site_info,
                         page_title='Contact Us - Get in Touch')

@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint for price prediction"""
    try:
        data = request.get_json()
        
        city = data.get('city', '')
        sqft = float(data.get('sqft', 0))
        bhk = int(data.get('bhk', 0))
        bathrooms = int(data.get('bathrooms', 0))
        age = int(data.get('age', 0))
        floor = int(data.get('floor', 1))
        
        # Validation
        if not city:
            return jsonify({'success': False, 'error': 'Please select a city'})
        
        if sqft < 100 or sqft > 10000:
            return jsonify({'success': False, 'error': 'Square footage must be between 100 and 10,000 sqft'})
        
        # Calculate price
        base_price = BASE_PRICES.get(city, 5000)
        price = base_price * sqft
        
        # Add premiums
        price += 500000 * bhk  # 5 lakhs per BHK
        price += 200000 * bathrooms  # 2 lakhs per bathroom
        price -= 10000 * age  # 10,000 depreciation per year
        price += 50000 * min(floor, 10)  # 50,000 premium per floor (max 10)
        
        # Add some randomness (10% variation)
        price *= np.random.uniform(0.9, 1.1)
        
        # Ensure minimum price
        price = max(price, 500000)  # Minimum 5 lakhs
        
        # Format price in Indian currency
        def format_indian_price(p):
            if p >= 10000000:  # Crores
                return f"₹{p/10000000:.2f} Crores"
            elif p >= 100000:  # Lakhs
                return f"₹{p/100000:.2f} Lakhs"
            else:
                return f"₹{p:,.0f}"
        
        return jsonify({
            'success': True,
            'predicted_price': format_indian_price(price),
            'price_numeric': float(price),
            'price_lakhs': float(price) / 100000,
            'features': {
                'city': city,
                'sqft': f"{sqft:,.0f}",
                'bhk': bhk,
                'bathrooms': bathrooms,
                'age': age,
                'floor': floor
            },
            'breakdown': {
                'price_per_sqft': f"₹{price/sqft:,.0f}",
                'base_city_price': f"₹{base_price:,.0f}/sqft"
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Prediction error: {str(e)}'
        })

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🏠 INDIAN HOUSE PRICE PREDICTOR WEBSITE")
    print("="*60)
    print("📄 Pages available:")
    print("   • Home: http://localhost:5000/")
    print("   • Price Predictor: http://localhost:5000/predictor")
    print("   • About: http://localhost:5000/about")
    print("   • Contact: http://localhost:5000/contact")
    print("="*60)
    app.run(debug=True, port=5000, use_reloader=False)