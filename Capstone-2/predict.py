"""
Flask API for Airbnb India Price Prediction

This service loads the trained model and provides a REST API for predictions.
"""

from flask import Flask, request, jsonify
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder
import os


# Initialize Flask app
app = Flask(__name__)

# Global variables to store model and artifacts
model = None
scaler = None
model_info = None


def load_model_artifacts():
    """Load the trained model and related artifacts"""
    global model, scaler, model_info
    
    try:
        # Load model
        with open('model.pkl', 'rb') as f:
            model = pickle.load(f)
        print("✓ Model loaded successfully")
        
        # Load model info
        with open('model_info.pkl', 'rb') as f:
            model_info = pickle.load(f)
        print("✓ Model info loaded successfully")
        
        # Load scaler if needed
        if model_info['uses_scaling'] and os.path.exists('scaler.pkl'):
            with open('scaler.pkl', 'rb') as f:
                scaler = pickle.load(f)
            print("✓ Scaler loaded successfully")
        
        print(f"\nModel: {model_info['model_name']}")
        print(f"Test RMSE: {model_info.get('test_rmse', 'N/A')}")
        print(f"Test R²: {model_info.get('test_r2', 'N/A')}")
        
        return True
    except Exception as e:
        print(f"Error loading model: {e}")
        return False


def prepare_features(data):
    """Prepare input features for prediction"""
    try:
        # Extract city from address
        city = data['address'].split(',')[0].strip()
        
        # Check if city is in top 10
        top_10_cities = model_info['top_10_cities']
        city_grouped = city if city in top_10_cities else 'Other'
        
        # Encode city (simple mapping based on sorted order)
        city_encoder_map = {city: idx for idx, city in enumerate(sorted(set(top_10_cities + ['Other'])))}
        city_encoded = city_encoder_map.get(city_grouped, 0)
        
        # Encode room type
        room_types = ['Entire condo', 'Entire home', 'Entire rental unit', 'Entire serviced apartment',
                     'Entire villa', 'Private room in home', 'Room in boutique hotel', 'Room in hotel',
                     'Shared room in rental unit']
        room_type_encoder_map = {rt: idx for idx, rt in enumerate(sorted(room_types))}
        room_type_encoded = room_type_encoder_map.get(data['roomType'], 0)
        
        # Create feature vector
        features = {
            'location/lat': data['location_lat'],
            'location/lng': data['location_lng'],
            'numberOfGuests': data['numberOfGuests'],
            'stars': data.get('stars', 4.65),  # Use median if not provided
            'isHostedBySuperhost': int(data.get('isHostedBySuperhost', False)),
            'roomType_encoded': room_type_encoded,
            'city_encoded': city_encoded
        }
        
        # Create DataFrame with correct column order
        df = pd.DataFrame([features])[model_info['feature_columns']]
        
        return df
    except Exception as e:
        raise ValueError(f"Error preparing features: {str(e)}")


@app.route('/')
def home():
    """Home endpoint with API information"""
    return jsonify({
        'service': 'Airbnb India Price Prediction API',
        'version': '1.0',
        'model': model_info['model_name'] if model_info else 'Not loaded',
        'endpoints': {
            '/predict': 'POST - Predict Airbnb listing price',
            '/health': 'GET - Health check',
            '/model-info': 'GET - Model information'
        },
        'status': 'running' if model is not None else 'model not loaded'
    })


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    if model is None:
        return jsonify({'status': 'unhealthy', 'message': 'Model not loaded'}), 503
    
    return jsonify({
        'status': 'healthy',
        'model_loaded': True,
        'model_name': model_info['model_name']
    })


@app.route('/model-info', methods=['GET'])
def get_model_info():
    """Get model information"""
    if model_info is None:
        return jsonify({'error': 'Model info not available'}), 404
    
    return jsonify({
        'model_name': model_info['model_name'],
        'features': model_info['feature_columns'],
        'uses_scaling': model_info['uses_scaling'],
        'test_rmse': model_info.get('test_rmse', 'N/A'),
        'test_r2': model_info.get('test_r2', 'N/A'),
        'top_cities': model_info['top_10_cities']
    })


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict Airbnb listing price
    
    Expected JSON input:
    {
        "address": "Mumbai, Maharashtra, India",
        "location_lat": 19.0760,
        "location_lng": 72.8777,
        "numberOfGuests": 4,
        "roomType": "Entire home",
        "stars": 4.5,
        "isHostedBySuperhost": false
    }
    """
    try:
        # Check if model is loaded
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 503
        
        # Get input data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No input data provided'}), 400
        
        # Validate required fields
        required_fields = ['address', 'location_lat', 'location_lng', 
                          'numberOfGuests', 'roomType']
        missing_fields = [field for field in required_fields if field not in data]
        
        if missing_fields:
            return jsonify({
                'error': 'Missing required fields',
                'missing_fields': missing_fields
            }), 400
        
        # Prepare features
        features_df = prepare_features(data)
        
        # Make prediction
        if model_info['uses_scaling'] and scaler is not None:
            features_scaled = scaler.transform(features_df)
            prediction = model.predict(features_scaled)[0]
        else:
            prediction = model.predict(features_df)[0]
        
        # Prepare response
        response = {
            'predicted_price_inr': round(float(prediction), 2),
            'predicted_price_usd': round(float(prediction) / 83, 2),  # Approximate conversion
            'input_data': {
                'address': data['address'],
                'numberOfGuests': data['numberOfGuests'],
                'roomType': data['roomType'],
                'stars': data.get('stars', 4.65),
                'isHostedBySuperhost': data.get('isHostedBySuperhost', False)
            },
            'model': model_info['model_name']
        }
        
        return jsonify(response)
    
    except ValueError as ve:
        return jsonify({'error': str(ve)}), 400
    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'}), 500


@app.route('/predict-batch', methods=['POST'])
def predict_batch():
    """
    Predict prices for multiple listings
    
    Expected JSON input:
    {
        "listings": [
            {...listing1...},
            {...listing2...}
        ]
    }
    """
    try:
        # Check if model is loaded
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 503
        
        # Get input data
        data = request.get_json()
        
        if not data or 'listings' not in data:
            return jsonify({'error': 'No listings provided'}), 400
        
        listings = data['listings']
        predictions = []
        
        for idx, listing in enumerate(listings):
            try:
                # Prepare features
                features_df = prepare_features(listing)
                
                # Make prediction
                if model_info['uses_scaling'] and scaler is not None:
                    features_scaled = scaler.transform(features_df)
                    prediction = model.predict(features_scaled)[0]
                else:
                    prediction = model.predict(features_df)[0]
                
                predictions.append({
                    'listing_index': idx,
                    'address': listing['address'],
                    'predicted_price_inr': round(float(prediction), 2)
                })
            except Exception as e:
                predictions.append({
                    'listing_index': idx,
                    'error': str(e)
                })
        
        return jsonify({
            'predictions': predictions,
            'total_listings': len(listings),
            'successful_predictions': len([p for p in predictions if 'error' not in p])
        })
    
    except Exception as e:
        return jsonify({'error': f'Batch prediction error: {str(e)}'}), 500


if __name__ == '__main__':
    print("\n" + "="*60)
    print("AIRBNB INDIA PRICE PREDICTION API")
    print("="*60 + "\n")
    
    # Load model
    if load_model_artifacts():
        print("\n" + "="*60)
        print("Starting Flask server...")
        print("="*60 + "\n")
        
        # Run Flask app
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("\nFailed to load model. Please run train.py first.")
        print("Exiting...\n")

# Ensure model artifacts are loaded when running under gunicorn
else:
    load_model_artifacts()
