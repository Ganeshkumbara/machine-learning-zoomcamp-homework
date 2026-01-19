# Airbnb India Price Prediction - Quick Setup Guide

## Quick Start (5 minutes)

### 1. Setup Environment
```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 2. Train Model
```bash
python train.py
```
Wait 2-3 minutes for training to complete.

### 3. Start API
```bash
python predict.py
```

### 4. Test API (in new terminal)
```bash
python test_api.py
```

## Using Docker

### Build and Run
```bash
# Train model first
python train.py

# Build Docker image
docker build -t airbnb-predictor .

# Run container
docker run -p 5000:5000 airbnb-predictor
```

### Test
```bash
curl http://localhost:5000/health
```

## API Example

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "address": "Mumbai, Maharashtra, India",
    "location_lat": 19.0760,
    "location_lng": 72.8777,
    "numberOfGuests": 4,
    "roomType": "Entire condo",
    "stars": 4.8,
    "isHostedBySuperhost": true
  }'
```

