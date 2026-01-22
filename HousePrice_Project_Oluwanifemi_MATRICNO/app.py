"""
House Price Prediction Web Application
Built with Streamlit
"""

import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# Page configuration
st.set_page_config(
    page_title="House Price Predictor",
    page_icon="🏠",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 0.5rem;
        font-size: 1.1rem;
        border-radius: 0.5rem;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .prediction-box {
        background-color: #f0f8ff;
        padding: 2rem;
        border-radius: 1rem;
        border: 2px solid #4CAF50;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Load model artifacts
@st.cache_resource
def load_model_artifacts():
    """Load the trained model, scaler, and feature names"""
    try:
        model_path = 'model/house_price_model.pkl'
        scaler_path = 'model/scaler.pkl'
        features_path = 'model/feature_names.pkl'
        metadata_path = 'model/model_metadata.pkl'

        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        feature_names = joblib.load(features_path)
        metadata = joblib.load(metadata_path)

        return model, scaler, feature_names, metadata
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None, None, None, None

# Load the model
model, scaler, feature_names, metadata = load_model_artifacts()

# App title and description
st.title("🏠 House Price Prediction System")
st.markdown("### Predict house prices based on property features")

if model is not None and metadata is not None:
    # Display model information
    with st.expander("ℹ️ Model Information", expanded=False):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Algorithm", metadata['model_name'])
        with col2:
            st.metric("R² Score", f"{metadata['test_r2']:.4f}")
        with col3:
            st.metric("RMSE", f"${metadata['test_rmse']:.4f}")
        with col4:
            st.metric("Features", metadata['n_features'])

    st.markdown("---")

    # Feature descriptions
    feature_descriptions = {
        'MedInc': ('Median Income', 'Median household income in block (in $10,000s)', 0.5, 15.0, 5.0),
        'HouseAge': ('House Age', 'Median age of houses in block (years)', 1.0, 52.0, 20.0),
        'AveRooms': ('Average Rooms', 'Average number of rooms per household', 3.0, 10.0, 6.0),
        'AveBedrms': ('Average Bedrooms', 'Average number of bedrooms per household', 1.0, 5.0, 3.0),
        'Population': ('Population', 'Block population', 100.0, 5000.0, 1500.0),
        'AveOccup': ('Average Occupancy', 'Average household size', 1.0, 6.0, 3.0),
        'Latitude': ('Latitude', 'Block latitude', 32.0, 42.0, 37.0),
        'Longitude': ('Longitude', 'Block longitude', -124.0, -114.0, -119.0)
    }

    # Input section
    st.subheader("📝 Enter Property Details")

    # Create input fields in columns
    col1, col2 = st.columns(2)

    input_data = {}

    with col1:
        st.markdown("#### Economic & Location Features")
        for feature in ['MedInc', 'Latitude', 'Longitude', 'Population']:
            if feature in feature_names:
                label, description, min_val, max_val, default_val = feature_descriptions[feature]
                input_data[feature] = st.number_input(
                    label,
                    min_value=float(min_val),
                    max_value=float(max_val),
                    value=float(default_val),
                    step=0.1,
                    help=description
                )

    with col2:
        st.markdown("#### Property Features")
        for feature in ['HouseAge', 'AveRooms', 'AveBedrms', 'AveOccup']:
            if feature in feature_names:
                label, description, min_val, max_val, default_val = feature_descriptions[feature]
                input_data[feature] = st.number_input(
                    label,
                    min_value=float(min_val),
                    max_value=float(max_val),
                    value=float(default_val),
                    step=0.1,
                    help=description
                )

    st.markdown("---")

    # Prediction button
    if st.button("🔮 Predict House Price", use_container_width=True):
        try:
            # Prepare input data in correct order
            input_df = pd.DataFrame([input_data])
            input_df = input_df[feature_names]  # Ensure correct feature order

            # Scale the input
            input_scaled = scaler.transform(input_df)

            # Make prediction
            prediction = model.predict(input_scaled)[0]

            # Convert to actual price (multiply by 100,000 as it's in units of $100,000)
            predicted_price = prediction * 100000

            # Display prediction
            st.markdown("### 🎯 Prediction Result")
            st.markdown(f"""
            <div class="prediction-box">
                <h2 style="text-align: center; color: #4CAF50; margin: 0;">
                    ${predicted_price:,.2f}
                </h2>
                <p style="text-align: center; color: #666; margin-top: 0.5rem;">
                    Estimated House Price
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Show input summary
            with st.expander("📊 Input Summary"):
                summary_df = pd.DataFrame({
                    'Feature': [feature_descriptions[f][0] for f in feature_names],
                    'Value': [input_data[f] for f in feature_names]
                })
                st.dataframe(summary_df, use_container_width=True, hide_index=True)

            # Prediction confidence (based on model metrics)
            st.info(f"ℹ️ This prediction is based on the {metadata['model_name']} model with an R² score of {metadata['test_r2']:.4f}")

        except Exception as e:
            st.error(f"❌ Error making prediction: {str(e)}")
            st.error("Please check your input values and try again.")

    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 1rem;">
        <p>House Price Prediction System | Powered by Machine Learning</p>
        <p style="font-size: 0.9rem;">Model: {model_name} | Accuracy: R² = {r2:.4f}</p>
    </div>
    """.format(model_name=metadata['model_name'], r2=metadata['test_r2']), unsafe_allow_html=True)

else:
    st.error("❌ Failed to load model. Please ensure the model files exist in the 'model' directory.")
    st.info("Required files: house_price_model.pkl, scaler.pkl, feature_names.pkl, model_metadata.pkl")
