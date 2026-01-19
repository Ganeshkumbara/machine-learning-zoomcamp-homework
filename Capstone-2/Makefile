.PHONY: help install train serve test docker-build docker-run clean

help:
	@echo "Airbnb India Price Prediction - Available Commands"
	@echo "=================================================="
	@echo "make install       - Install dependencies in virtual environment"
	@echo "make train         - Train the model"
	@echo "make serve         - Start the Flask API server"
	@echo "make test          - Test the API"
	@echo "make docker-build  - Build Docker image"
	@echo "make docker-run    - Run Docker container"
	@echo "make clean         - Clean generated files"
	@echo ""

install:
	python -m venv venv
	@echo "Virtual environment created. Activate it with:"
	@echo "  Windows: venv\\Scripts\\activate"
	@echo "  Linux/Mac: source venv/bin/activate"
	@echo "Then run: pip install -r requirements.txt"

train:
	python train.py

serve:
	python predict.py

test:
	python test_api.py

docker-build:
	docker build -t airbnb-price-predictor .

docker-run:
	docker run -p 5000:5000 airbnb-price-predictor

clean:
	rm -f model.pkl scaler.pkl model_info.pkl
	rm -rf __pycache__
	rm -rf .ipynb_checkpoints
	@echo "Cleaned generated files"
