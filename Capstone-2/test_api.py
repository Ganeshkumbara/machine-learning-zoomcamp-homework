"""
Test script for the Airbnb price prediction API

This script sends sample requests to the prediction service.
"""

import requests
import json
import os


# API endpoint (override with env var BASE_URL)
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


def test_health():
    """Test health endpoint"""
    print("\n" + "="*60)
    print("Testing Health Endpoint")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_model_info():
    """Test model info endpoint"""
    print("\n" + "="*60)
    print("Testing Model Info Endpoint")
    print("="*60)
    
    response = requests.get(f"{BASE_URL}/model-info")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_prediction():
    """Test prediction endpoint"""
    print("\n" + "="*60)
    print("Testing Prediction Endpoint")
    print("="*60)
    
    # Sample listing 1: Luxury apartment in Mumbai
    listing1 = {
        "address": "Mumbai, Maharashtra, India",
        "location_lat": 19.0760,
        "location_lng": 72.8777,
        "numberOfGuests": 4,
        "roomType": "Entire condo",
        "stars": 4.8,
        "isHostedBySuperhost": True
    }
    
    print("\nSample 1: Luxury apartment in Mumbai")
    print(f"Input: {json.dumps(listing1, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=listing1)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Sample listing 2: Budget room in Goa
    listing2 = {
        "address": "Goa, India",
        "location_lat": 15.2993,
        "location_lng": 74.1240,
        "numberOfGuests": 2,
        "roomType": "Private room in home",
        "stars": 4.2,
        "isHostedBySuperhost": False
    }
    
    print("\n" + "-"*60)
    print("\nSample 2: Budget room in Goa")
    print(f"Input: {json.dumps(listing2, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=listing2)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Sample listing 3: Entire villa in Jaipur
    listing3 = {
        "address": "Jaipur, Rajasthan, India",
        "location_lat": 26.9124,
        "location_lng": 75.7873,
        "numberOfGuests": 8,
        "roomType": "Entire villa",
        "stars": 4.9,
        "isHostedBySuperhost": True
    }
    
    print("\n" + "-"*60)
    print("\nSample 3: Entire villa in Jaipur")
    print(f"Input: {json.dumps(listing3, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict", json=listing3)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def test_batch_prediction():
    """Test batch prediction endpoint"""
    print("\n" + "="*60)
    print("Testing Batch Prediction Endpoint")
    print("="*60)
    
    batch_data = {
        "listings": [
            {
                "address": "Delhi, India",
                "location_lat": 28.6139,
                "location_lng": 77.2090,
                "numberOfGuests": 3,
                "roomType": "Entire home",
                "stars": 4.5,
                "isHostedBySuperhost": False
            },
            {
                "address": "Bangalore, Karnataka, India",
                "location_lat": 12.9716,
                "location_lng": 77.5946,
                "numberOfGuests": 2,
                "roomType": "Entire condo",
                "stars": 4.7,
                "isHostedBySuperhost": True
            }
        ]
    }
    
    print(f"\nInput: {json.dumps(batch_data, indent=2)}")
    
    response = requests.post(f"{BASE_URL}/predict-batch", json=batch_data)
    print(f"\nStatus Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("AIRBNB PRICE PREDICTION API - TEST SUITE")
    print("="*60)
    
    try:
        # Test health
        test_health()
        
        # Test model info
        test_model_info()
        
        # Test single predictions
        test_prediction()
        
        # Test batch predictions
        test_batch_prediction()
        
        print("\n" + "="*60)
        print("All tests completed!")
        print("="*60 + "\n")
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API.")
        print("Please make sure the Flask server is running:")
        print("  python predict.py\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
