# Deployment Screenshots

## Local Development

### 1. Training the Model
```
python train.py
```

### 2. Starting the Flask API
```
python predict.py
```

### 3. Testing Predictions
```
python test_api.py
```

### 4. API Response Example
```
curl http://localhost:5000/predict -X POST -H "Content-Type: application/json" -d @sample_input.json
```

## Docker Deployment

### 1. Building Docker Image
```
docker build -t airbnb-predictor .
```

### 2. Running Container
```
docker run -p 5000:5000 airbnb-predictor
```

### 3. Container Health Check
```
docker ps
curl http://localhost:5000/health
```


