"""
House Price Prediction Web Application
Flask-based application for Vercel deployment
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

# Load model artifacts at startup
MODEL_DIR = 'model'
model = None
scaler = None
feature_names = None
metadata = None

def load_model_artifacts():
    """Load all model artifacts"""
    global model, scaler, feature_names, metadata
    try:
        model = joblib.load(os.path.join(MODEL_DIR, 'house_price_model.pkl'))
        scaler = joblib.load(os.path.join(MODEL_DIR, 'scaler.pkl'))
        feature_names = joblib.load(os.path.join(MODEL_DIR, 'feature_names.pkl'))
        metadata = joblib.load(os.path.join(MODEL_DIR, 'model_metadata.pkl'))
        return True
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return False

# Load models when app starts
load_model_artifacts()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html',
                         model_info=metadata if metadata else {})

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    try:
        # Get form data
        input_data = {
            'MedInc': float(request.form.get('MedInc', 0)),
            'HouseAge': float(request.form.get('HouseAge', 0)),
            'AveRooms': float(request.form.get('AveRooms', 0)),
            'AveBedrms': float(request.form.get('AveBedrms', 0)),
            'Population': float(request.form.get('Population', 0)),
            'AveOccup': float(request.form.get('AveOccup', 0)),
            'Latitude': float(request.form.get('Latitude', 0)),
            'Longitude': float(request.form.get('Longitude', 0))
        }

        # Validate inputs
        if any(v == 0 for v in input_data.values()):
            return render_template('index.html',
                                 error="Please fill in all fields",
                                 model_info=metadata if metadata else {})

        # Create DataFrame with correct feature order
        input_df = pd.DataFrame([input_data])
        input_df = input_df[feature_names]

        # Scale the input
        input_scaled = scaler.transform(input_df)

        # Make prediction
        prediction = model.predict(input_scaled)[0]

        # Convert to actual price (multiply by 100,000)
        predicted_price = prediction * 100000

        return render_template('index.html',
                             prediction=predicted_price,
                             input_data=input_data,
                             model_info=metadata if metadata else {})

    except Exception as e:
        return render_template('index.html',
                             error=f"Error making prediction: {str(e)}",
                             model_info=metadata if metadata else {})

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions (JSON)"""
    try:
        data = request.get_json()

        # Create DataFrame
        input_df = pd.DataFrame([data])
        input_df = input_df[feature_names]

        # Scale and predict
        input_scaled = scaler.transform(input_df)
        prediction = model.predict(input_scaled)[0]
        predicted_price = prediction * 100000

        return jsonify({
            'success': True,
            'predicted_price': predicted_price,
            'model': metadata['model_name'] if metadata else 'Unknown',
            'r2_score': metadata['test_r2'] if metadata else 0
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'scaler_loaded': scaler is not None
    })

if __name__ == '__main__':
    app.run(debug=True)
