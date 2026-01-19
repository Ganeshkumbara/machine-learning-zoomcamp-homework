"""
Train script for Airbnb India Price Prediction Model

This script trains multiple models and saves the best performing model.
"""

import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import xgboost as xgb
import warnings
warnings.filterwarnings('ignore')


def load_and_prepare_data(data_path='Airbnb_India_Top_500.csv'):
    """Load and prepare the data for modeling"""
    print("Loading data...")
    df = pd.read_csv(data_path)
    print(f"Data loaded: {df.shape}")
    
    # Handle missing values
    print("Handling missing values...")
    df['stars'].fillna(df['stars'].median(), inplace=True)
    
    # Create city feature
    df['city'] = df['address'].str.split(',').str[0].str.strip()
    
    # Get top 10 cities
    top_10_cities = df['city'].value_counts().head(10).index.tolist()
    df['city_grouped'] = df['city'].apply(lambda x: x if x in top_10_cities else 'Other')
    
    # Encode categorical variables
    df['roomType_encoded'] = LabelEncoder().fit_transform(df['roomType'])
    df['city_encoded'] = LabelEncoder().fit_transform(df['city_grouped'])
    df['isHostedBySuperhost'] = df['isHostedBySuperhost'].astype(int)
    
    # Select features
    feature_columns = [
        'location/lat', 'location/lng', 'numberOfGuests', 'stars',
        'isHostedBySuperhost', 'roomType_encoded', 'city_encoded'
    ]
    
    X = df[feature_columns]
    y = df['pricing/rate/amount']
    
    print(f"Features prepared: {X.shape}")
    
    return X, y, top_10_cities, feature_columns


def split_data(X, y, test_size=0.2, val_size=0.2, random_state=42):
    """Split data into train, validation, and test sets"""
    print("Splitting data...")
    
    # First split: train+val and test
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    
    # Second split: train and val
    val_ratio = val_size / (1 - test_size)
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=val_ratio, random_state=random_state
    )
    
    print(f"Train: {X_train.shape}, Val: {X_val.shape}, Test: {X_test.shape}")
    
    return X_train, X_val, X_test, y_train, y_val, y_test


def evaluate_model(model, X, y, model_name):
    """Evaluate model performance"""
    y_pred = model.predict(X)
    rmse = np.sqrt(mean_squared_error(y, y_pred))
    mae = mean_absolute_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    print(f"\n{model_name}:")
    print(f"  RMSE: {rmse:.2f}")
    print(f"  MAE: {mae:.2f}")
    print(f"  R²: {r2:.4f}")
    
    return {'model_name': model_name, 'rmse': rmse, 'mae': mae, 'r2': r2}


def train_linear_models(X_train, y_train, X_val, y_val):
    """Train linear models with hyperparameter tuning"""
    print("\n" + "="*60)
    print("Training Linear Models")
    print("="*60)
    
    # Scale features for linear models
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_val_scaled = scaler.transform(X_val)
    
    results = []
    
    # Ridge Regression
    print("\nTraining Ridge Regression...")
    ridge_params = {'alpha': [0.1, 1.0, 10.0, 100.0, 1000.0]}
    ridge = GridSearchCV(
        Ridge(), ridge_params, cv=5, 
        scoring='neg_mean_squared_error', n_jobs=-1
    )
    ridge.fit(X_train_scaled, y_train)
    print(f"Best alpha: {ridge.best_params_['alpha']}")
    
    results.append({
        'model': ridge,
        'scaler': scaler,
        'uses_scaling': True,
        **evaluate_model(ridge, X_val_scaled, y_val, "Ridge")
    })
    
    # Lasso Regression
    print("\nTraining Lasso Regression...")
    lasso_params = {'alpha': [0.1, 1.0, 10.0, 100.0, 1000.0]}
    lasso = GridSearchCV(
        Lasso(max_iter=10000), lasso_params, cv=5,
        scoring='neg_mean_squared_error', n_jobs=-1
    )
    lasso.fit(X_train_scaled, y_train)
    print(f"Best alpha: {lasso.best_params_['alpha']}")
    
    results.append({
        'model': lasso,
        'scaler': scaler,
        'uses_scaling': True,
        **evaluate_model(lasso, X_val_scaled, y_val, "Lasso")
    })
    
    return results


def train_tree_models(X_train, y_train, X_val, y_val):
    """Train tree-based models with hyperparameter tuning"""
    print("\n" + "="*60)
    print("Training Tree-Based Models")
    print("="*60)
    
    results = []
    
    # Random Forest
    print("\nTraining Random Forest...")
    rf_params = {
        'n_estimators': [100, 200],
        'max_depth': [10, 20, None],
        'min_samples_split': [2, 5],
        'min_samples_leaf': [1, 2]
    }
    rf = GridSearchCV(
        RandomForestRegressor(random_state=42), rf_params, cv=3,
        scoring='neg_mean_squared_error', n_jobs=-1
    )
    rf.fit(X_train, y_train)
    print(f"Best params: {rf.best_params_}")
    
    results.append({
        'model': rf,
        'scaler': None,
        'uses_scaling': False,
        **evaluate_model(rf, X_val, y_val, "Random Forest")
    })
    
    # Gradient Boosting
    print("\nTraining Gradient Boosting...")
    gb_params = {
        'n_estimators': [100, 200],
        'learning_rate': [0.01, 0.1],
        'max_depth': [3, 5],
        'min_samples_split': [2, 5]
    }
    gb = GridSearchCV(
        GradientBoostingRegressor(random_state=42), gb_params, cv=3,
        scoring='neg_mean_squared_error', n_jobs=-1
    )
    gb.fit(X_train, y_train)
    print(f"Best params: {gb.best_params_}")
    
    results.append({
        'model': gb,
        'scaler': None,
        'uses_scaling': False,
        **evaluate_model(gb, X_val, y_val, "Gradient Boosting")
    })
    
    # XGBoost
    print("\nTraining XGBoost...")
    xgb_params = {
        'n_estimators': [100, 200],
        'learning_rate': [0.01, 0.1],
        'max_depth': [3, 5, 7],
        'subsample': [0.8, 1.0]
    }
    xgb_model = GridSearchCV(
        xgb.XGBRegressor(random_state=42), xgb_params, cv=3,
        scoring='neg_mean_squared_error', n_jobs=-1
    )
    xgb_model.fit(X_train, y_train)
    print(f"Best params: {xgb_model.best_params_}")
    
    results.append({
        'model': xgb_model,
        'scaler': None,
        'uses_scaling': False,
        **evaluate_model(xgb_model, X_val, y_val, "XGBoost")
    })
    
    return results


def select_best_model(all_results):
    """Select the best model based on validation RMSE"""
    best_result = min(all_results, key=lambda x: x['rmse'])
    return best_result


def save_model(model_result, feature_columns, top_10_cities, X_test, y_test):
    """Save the best model and related artifacts"""
    print("\n" + "="*60)
    print("Saving Model")
    print("="*60)
    
    model = model_result['model']
    
    # Evaluate on test set
    if model_result['uses_scaling']:
        X_test_prepared = model_result['scaler'].transform(X_test)
    else:
        X_test_prepared = X_test
    
    test_eval = evaluate_model(model, X_test_prepared, y_test, 
                              f"{model_result['model_name']} (Test)")
    
    # Save model
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("\n✓ Saved: model.pkl")
    
    # Save scaler if needed
    if model_result['uses_scaling']:
        with open('scaler.pkl', 'wb') as f:
            pickle.dump(model_result['scaler'], f)
        print("✓ Saved: scaler.pkl")
    
    # Save model info
    model_info = {
        'feature_columns': feature_columns,
        'model_name': model_result['model_name'],
        'uses_scaling': model_result['uses_scaling'],
        'top_10_cities': top_10_cities,
        'validation_rmse': model_result['rmse'],
        'validation_r2': model_result['r2'],
        'test_rmse': test_eval['rmse'],
        'test_r2': test_eval['r2']
    }
    
    with open('model_info.pkl', 'wb') as f:
        pickle.dump(model_info, f)
    print("✓ Saved: model_info.pkl")
    
    print(f"\n{'='*60}")
    print(f"Best Model: {model_result['model_name']}")
    print(f"Validation RMSE: {model_result['rmse']:.2f}")
    print(f"Test RMSE: {test_eval['rmse']:.2f}")
    print(f"Test R²: {test_eval['r2']:.4f}")
    print(f"{'='*60}\n")


def main():
    """Main training pipeline"""
    print("\n" + "="*60)
    print("AIRBNB INDIA PRICE PREDICTION - MODEL TRAINING")
    print("="*60)
    
    # Load and prepare data
    X, y, top_10_cities, feature_columns = load_and_prepare_data()
    
    # Split data
    X_train, X_val, X_test, y_train, y_val, y_test = split_data(X, y)
    
    # Train models
    linear_results = train_linear_models(X_train, y_train, X_val, y_val)
    tree_results = train_tree_models(X_train, y_train, X_val, y_val)
    
    # Combine results
    all_results = linear_results + tree_results
    
    # Select best model
    print("\n" + "="*60)
    print("Model Comparison (Validation Set)")
    print("="*60)
    for result in sorted(all_results, key=lambda x: x['rmse']):
        print(f"{result['model_name']:20s} - RMSE: {result['rmse']:8.2f}, "
              f"MAE: {result['mae']:8.2f}, R²: {result['r2']:.4f}")
    
    best_model = select_best_model(all_results)
    
    # Save model
    save_model(best_model, feature_columns, top_10_cities, X_test, y_test)
    
    print("Training completed successfully!")


if __name__ == "__main__":
    main()
