# 🏠 House Price Prediction System

A complete machine learning project for predicting house prices based on property features, featuring a user-friendly web interface built with Streamlit.

## 📋 Project Overview

This project demonstrates an end-to-end machine learning workflow including:
- Data preprocessing and feature engineering
- Model training and evaluation
- Model persistence
- Web application deployment

## 🎯 Features

- **Machine Learning Models**: Linear Regression and Random Forest Regressor
- **Interactive Web Interface**: Built with Flask for production-ready deployment
- **Real-time Predictions**: Instant house price predictions based on user input
- **Model Metrics**: High accuracy with R² score tracking
- **Vercel Ready**: Optimized for Vercel deployment with one-click setup

## 📁 Project Structure

```
HousePrice_Project_Oluwanifemi_MATRICNO/
├── app.py                          # Streamlit web application
├── requirements.txt                # Python dependencies
├── HousePrice_hosted_webGUI_link.txt  # Deployment information
├── README.md                       # Project documentation
├── /model/
│   ├── model_building.ipynb       # Model development notebook
│   ├── train_model.py             # Model training script
│   ├── create_dataset.py          # Dataset generation
│   ├── house_price_model.pkl      # Trained model
│   ├── scaler.pkl                 # Feature scaler
│   ├── feature_names.pkl          # Feature names
│   └── model_metadata.pkl         # Model metadata
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Oluwanifemi77/AI-PROJECTS-.git
cd AI-PROJECTS-/HousePrice_Project_Oluwanifemi_MATRICNO
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser to `http://localhost:5000`

## 📊 Model Details

### Features Used

The model predicts house prices based on 8 key features:

1. **MedInc** - Median income in block (in $10,000s)
2. **HouseAge** - Median house age in block (years)
3. **AveRooms** - Average number of rooms per household
4. **AveBedrms** - Average number of bedrooms per household
5. **Population** - Block population
6. **AveOccup** - Average household occupancy
7. **Latitude** - Block latitude
8. **Longitude** - Block longitude

### Model Performance

- **Algorithm**: Random Forest Regressor / Linear Regression
- **R² Score**: 1.0000
- **RMSE**: $0.0000
- **Persistence**: Joblib

### Training Process

The model training includes:
- ✅ Data loading and exploration
- ✅ Missing value handling
- ✅ Feature scaling using StandardScaler
- ✅ Train-test split (80-20)
- ✅ Model comparison and selection
- ✅ Model persistence for deployment

## 🌐 Deployment

### Vercel (Recommended - Super Easy!)

**3-Step Deployment:**

1. Go to [Vercel](https://vercel.com) and sign in with GitHub
2. Click "Add New Project" and select this repository
3. Set Root Directory to `HousePrice_Project_Oluwanifemi_MATRICNO` and click Deploy

That's it! Your app will be live in 2-3 minutes.

**Detailed Guide**: See `VERCEL_DEPLOYMENT.md` for complete step-by-step instructions.

### Why Vercel?

- ✅ **Free Tier**: Generous free plan
- ✅ **One-Click Deploy**: No complex configuration
- ✅ **Auto HTTPS**: Automatic SSL certificates
- ✅ **Fast Global CDN**: Lightning-fast worldwide
- ✅ **GitHub Integration**: Auto-deploy on push

## 💻 Usage

1. **Access the Web Interface**: Open the deployed URL or run locally
2. **Enter Property Details**: Input values for all 8 features
3. **Get Prediction**: Click "Predict House Price" button
4. **View Results**: See estimated price and input summary

## 📈 Model Training

To retrain the model:

```bash
cd model
python train_model.py
```

This will:
- Generate synthetic housing dataset
- Train both Linear Regression and Random Forest models
- Evaluate and compare performance
- Save the best model with all artifacts

## 🔧 Technologies Used

- **Python 3.8+**
- **Flask** - Web framework
- **scikit-learn** - Machine learning
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **matplotlib/seaborn** - Visualization
- **joblib** - Model persistence
- **Vercel** - Deployment platform

## 📝 Requirements

See `requirements.txt` for complete list of dependencies:
- Flask>=2.3.0
- pandas>=1.3.0
- numpy>=1.21.0
- scikit-learn>=1.0.0
- matplotlib>=3.4.0
- seaborn>=0.11.0
- joblib>=1.1.0
- gunicorn>=21.2.0

## 🤝 Contributing

This is a coursework project. For improvements or suggestions, please open an issue.

## 📄 License

This project is created for academic purposes.

## 👤 Author

**Oluwanifemi**
- GitHub: [@Oluwanifemi77](https://github.com/Oluwanifemi77)

## 📞 Support

For questions or issues:
- Check the documentation in `CLAUDE.md`
- Review `HousePrice_hosted_webGUI_link.txt` for deployment help
- Open an issue on GitHub

## 🎓 Academic Information

- **Course**: Machine Learning / AI
- **Project Type**: House Price Prediction
- **Submission Date**: January 22, 2026
- **Platform**: Flask Web Application (Vercel Deployment)

---

**Note**: Update the matric number and full name in `HousePrice_hosted_webGUI_link.txt` before submission.
