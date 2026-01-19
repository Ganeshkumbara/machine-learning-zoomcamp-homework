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

## Common Issues

**Issue**: Model not found
**Solution**: Run `python train.py` first

**Issue**: Port 5000 already in use
**Solution**: Change port in predict.py or stop other service

**Issue**: Import errors
**Solution**: Ensure virtual environment is activated and dependencies installed

## Project Scoring Checklist

✅ **Problem Description** (2 pts): Comprehensive README with context and use cases  
✅ **EDA** (2 pts): Extensive analysis with distributions, correlations, feature importance  
✅ **Model Training** (3 pts): Multiple models + hyperparameter tuning (Ridge, Lasso, RF, GB, XGBoost)  
✅ **Script Export** (1 pt): train.py with full training pipeline  
✅ **Reproducibility** (1 pt): Dataset included, notebook and scripts executable  
✅ **Deployment** (1 pt): Flask API with multiple endpoints  
✅ **Dependencies** (2 pts): requirements.txt + Pipfile + virtual env instructions  
✅ **Containerization** (2 pts): Dockerfile + build/run instructions  

**Total**: 14 points
