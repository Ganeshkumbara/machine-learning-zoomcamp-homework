# Airbnb India Price Prediction

A machine learning project to predict Airbnb listing prices across India based on property features, location, amenities, and host characteristics. This project demonstrates end-to-end ML workflow including data exploration, model training, deployment, and containerization.

## 📋 Problem Description

### Business Context
Airbnb hosts in India need to price their properties competitively to attract guests while maximizing revenue. Setting the right price requires understanding various factors like location, property type, amenities, and market dynamics. This project builds a predictive model to estimate optimal nightly rates for Airbnb listings across major Indian cities.

### Solution
We developed a machine learning regression model that predicts listing prices (in INR) based on:
- **Location**: Geographic coordinates and city
- **Property Features**: Room type, guest capacity
- **Quality Indicators**: Star ratings, superhost status

The model is deployed as a REST API service that can provide real-time price predictions for new listings or pricing optimization for existing properties.

### Use Cases
1. **New Hosts**: Get pricing recommendations when listing a new property
2. **Existing Hosts**: Optimize pricing based on property features
3. **Airbnb Platform**: Provide data-driven pricing suggestions to hosts
4. **Market Analysis**: Understand pricing trends across different Indian cities

## 📊 Dataset

### Source
- **Dataset**: Airbnb India Top 500 listings
- **File**: `Airbnb_India_Top_500.csv` (included in repository)
- **Size**: 500 listings across major Indian cities

### Features
| Feature | Type | Description |
|---------|------|-------------|
| `address` | Text | Full address of the listing |
| `isHostedBySuperhost` | Boolean | Whether host is a superhost |
| `location/lat` | Float | Latitude coordinate |
| `location/lng` | Float | Longitude coordinate |
| `name` | Text | Listing name/title |
| `numberOfGuests` | Integer | Maximum guest capacity |
| `pricing/rate/amount` | Integer | **Target**: Nightly rate in INR |
| `roomType` | Categorical | Type of accommodation |
| `stars` | Float | Average rating (0-5) |

### Data Statistics
- **Price Range**: ₹129 - ₹36,079 INR per night
- **Average Price**: ₹938 INR
- **Missing Values**: ~60% in stars column (imputed with median)
- **Cities Covered**: Mumbai, Delhi, Goa, Bangalore, Jaipur, Manali, and more

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip or pipenv
- Docker (optional, for containerized deployment)

### Installation

#### Option 1: Using Virtual Environment (Recommended)

```bash
# Clone the repository
cd Capstone-2

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### Option 2: Using Pipenv

```bash
# Install pipenv if not already installed
pip install pipenv

# Install dependencies and create virtual environment
pipenv install

# Activate the environment
pipenv shell
```

### Training the Model

```bash
# Run the training script
python train.py
```

This will:
- Load and prepare the data
- Train multiple models (Ridge, Lasso, Random Forest, Gradient Boosting, XGBoost)
- Perform hyperparameter tuning using Grid Search
- Select the best model based on validation RMSE
- Save the trained model and artifacts

**Output files**:
- `model.pkl`: Trained model
- `model_info.pkl`: Model metadata and performance metrics
- `scaler.pkl`: Feature scaler (if using linear models)

### Running the Prediction Service

```bash
# Start the Flask API
python predict.py
```

The API will be available at `http://localhost:5000`

### Testing the API

```bash
# In a new terminal (keep the API running)
python test_api.py
```

Or use curl:

```bash
# Health check
curl http://localhost:5000/health

# Get model info
curl http://localhost:5000/model-info

# Make a prediction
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

## 🐳 Docker Deployment

### Build the Docker Image

```bash
# Make sure you've trained the model first (model.pkl should exist)
python train.py

# Build the Docker image
docker build -t airbnb-price-predictor .
```

### Run the Container

```bash
# Run the container
docker run -p 5000:5000 airbnb-price-predictor

# Or run in detached mode
docker run -d -p 5000:5000 --name airbnb-api airbnb-price-predictor
```

### Check Container Status

```bash
# View logs
docker logs airbnb-api

# Check health
curl http://localhost:5000/health

# Stop container
docker stop airbnb-api

# Remove container
docker rm airbnb-api
```

## 📓 Jupyter Notebook

The project includes a comprehensive Jupyter notebook (`notebook.ipynb`) with:

### 1. Data Preparation & Cleaning
- Loading and initial exploration
- Missing value analysis and imputation
- Data type conversions
- Feature engineering

### 2. Extensive EDA
- **Target Variable Analysis**: Distribution, skewness, outliers
- **Numerical Features**: Histograms, statistics, outlier detection
- **Categorical Features**: Value counts, price relationships
- **Geographic Analysis**: Spatial distribution of listings
- **Correlation Analysis**: Feature relationships and heatmaps
- **Feature Importance**: Analysis from tree-based models

### 3. Model Selection & Training
- **Linear Models**: Ridge and Lasso regression with regularization tuning
- **Tree-based Models**: Random Forest, Gradient Boosting, XGBoost
- **Hyperparameter Tuning**: Grid Search CV for all models
- **Model Comparison**: RMSE, MAE, and R² metrics
- **Feature Importance**: From Random Forest and XGBoost

### 4. Model Evaluation
- Train/validation/test split (60/20/20)
- Cross-validation results
- Prediction vs actual plots
- Residual analysis

### Running the Notebook

```bash
# Install Jupyter (if not already installed)
pip install jupyter

# Start Jupyter
jupyter notebook notebook.ipynb
```

## 🏗️ Project Structure

```
Capstone-2/
├── Airbnb_India_Top_500.csv    # Dataset
├── notebook.ipynb               # Exploratory analysis & model development
├── train.py                     # Model training script
├── predict.py                   # Flask API service
├── test_api.py                  # API testing script
├── requirements.txt             # Python dependencies
├── Pipfile                      # Pipenv configuration
├── Dockerfile                   # Docker configuration
├── .dockerignore               # Docker ignore file
├── README.md                    # This file
├── model.pkl                    # Trained model (generated)
├── model_info.pkl              # Model metadata (generated)
└── scaler.pkl                   # Feature scaler (generated, if needed)
```

## 🎯 Model Performance

### Models Evaluated
1. **Ridge Regression** - Linear model with L2 regularization
2. **Lasso Regression** - Linear model with L1 regularization
3. **Random Forest** - Ensemble of decision trees
4. **Gradient Boosting** - Sequential tree-based ensemble
5. **XGBoost** - Optimized gradient boosting

### Best Model Results
*(Results will vary based on the actual training run)*

**Validation Set**:
- RMSE: 1002.45 INR
- MAE: 472.99 INR
- R²: 0.520

**Test Set**:
- RMSE: 1194.36 INR
- MAE: 512.42 INR
- R²: 0.256

### Feature Importance
Top features influencing price predictions:
1. Room type (entire property vs shared room)
2. Number of guests
3. Location (city and coordinates)
4. Star ratings
5. Superhost status

## 🔌 API Documentation

### Endpoints

#### `GET /`
Health check and API information
```json
{
  "service": "Airbnb India Price Prediction API",
  "version": "1.0",
  "model": "XGBoost",
  "status": "running"
}
```

#### `GET /health`
Service health status
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

#### `GET /model-info`
Model information and metrics
```json
{
  "model_name": "XGBoost",
  "test_rmse": 1234.56,
  "test_r2": 0.85,
  "features": ["location/lat", "location/lng", ...]
}
```

#### `POST /predict`
Predict price for a single listing

**Request**:
```json
{
  "address": "Mumbai, Maharashtra, India",
  "location_lat": 19.0760,
  "location_lng": 72.8777,
  "numberOfGuests": 4,
  "roomType": "Entire condo",
  "stars": 4.8,
  "isHostedBySuperhost": true
}
```

**Response**:
```json
{
  "predicted_price_inr": 1250.50,
  "predicted_price_usd": 15.07,
  "model": "XGBoost"
}
```

#### `POST /predict-batch`
Predict prices for multiple listings

**Request**:
```json
{
  "listings": [
    { ... listing1 ... },
    { ... listing2 ... }
  ]
}
```

**Response**:
```json
{
  "predictions": [
    {"listing_index": 0, "predicted_price_inr": 1250.50},
    {"listing_index": 1, "predicted_price_inr": 890.25}
  ],
  "total_listings": 2,
  "successful_predictions": 2
}
```

## 🔧 Dependencies

### Core Libraries
- **pandas** (2.0.3): Data manipulation
- **numpy** (1.24.3): Numerical computing
- **scikit-learn** (1.3.0): ML algorithms and utilities
- **xgboost** (1.7.6): Gradient boosting

### Visualization
- **matplotlib** (3.7.2): Plotting
- **seaborn** (0.12.2): Statistical visualization

### Web Service
- **Flask** (2.3.2): Web framework
- **gunicorn** (21.2.0): WSGI HTTP server

### Testing
- **requests** (2.31.0): HTTP library

## 📈 Model Training Details

### Data Preprocessing
1. **Missing Value Imputation**: Stars filled with median (4.65)
2. **Feature Engineering**: 
   - City extraction from address
   - Top 10 cities encoded, others grouped as "Other"
3. **Encoding**:
   - Label encoding for categorical variables
   - Binary encoding for superhost status
4. **Scaling**: StandardScaler for linear models

### Hyperparameter Tuning

**Ridge/Lasso**:
- Alpha: [0.1, 1.0, 10.0, 100.0, 1000.0]
- CV: 5-fold

**Random Forest**:
- n_estimators: [100, 200]
- max_depth: [10, 20, None]
- min_samples_split: [2, 5]
- min_samples_leaf: [1, 2]
- CV: 3-fold

**Gradient Boosting**:
- n_estimators: [100, 200]
- learning_rate: [0.01, 0.1]
- max_depth: [3, 5]
- min_samples_split: [2, 5]
- CV: 3-fold

**XGBoost**:
- n_estimators: [100, 200]
- learning_rate: [0.01, 0.1]
- max_depth: [3, 5, 7]
- subsample: [0.8, 1.0]
- CV: 3-fold

## 🎓 Key Findings

1. **Price Distribution**: Highly right-skewed with median ₹508 and outliers up to ₹36K
2. **Location Impact**: Mumbai and Delhi have higher average prices than other cities
3. **Room Type**: Entire properties command 2-3x premium over shared rooms
4. **Superhost Effect**: Superhosts charge ~15% more on average
5. **Capacity**: Strong positive correlation with price (0.5+ correlation)
6. **Ratings**: Listings with 4.8+ stars have significantly higher prices

## 🚢 Deployment Options

### Local Development
```bash
python predict.py
# Access at http://localhost:5000
```

### Production with Gunicorn
```bash
gunicorn --bind 0.0.0.0:5000 --workers 4 predict:app
```

### Docker Container
```bash
docker run -p 5000:5000 airbnb-price-predictor
```

### Cloud Deployment
The containerized application can be deployed to:
- **AWS**: ECS, EKS, or Elastic Beanstalk
- **Google Cloud**: Cloud Run or GKE
- **Azure**: Container Instances or AKS
- **Heroku**: Container Registry
- **DigitalOcean**: App Platform

## 🧪 Testing

### Run Unit Tests
```bash
python test_api.py
```

### Manual Testing
```bash
# Test health
curl http://localhost:5000/health

# Test prediction
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d @sample_input.json
```

## 📝 Future Improvements

1. **Feature Enhancement**:
   - Add amenities (WiFi, parking, pool)
   - Include seasonal pricing factors
   - Incorporate booking lead time

2. **Model Improvements**:
   - Ensemble stacking
   - Deep learning models
   - Time series for price trends

3. **API Enhancements**:
   - Authentication and rate limiting
   - Caching for faster responses
   - Batch processing optimization

4. **Deployment**:
   - CI/CD pipeline
   - Monitoring and logging
   - A/B testing framework

## 👤 Author

Machine Learning Zoomcamp - Capstone Project 2

## 📄 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

**Note**: This project demonstrates ML engineering best practices including data exploration, model selection, hyperparameter tuning, deployment, and containerization for production use.
