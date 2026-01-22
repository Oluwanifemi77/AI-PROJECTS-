# CLAUDE.md - AI Assistant Guide

## Project Overview

This repository contains AI/Machine Learning projects, primarily focused on a **House Price Prediction** application. The project demonstrates end-to-end ML workflow from model development to web deployment.

**Project Type:** Machine Learning - Regression
**Primary Use Case:** House price prediction based on property features
**Tech Stack:** Python, Flask/Streamlit/FastAPI, scikit-learn/Prophet

## Repository Structure

The expected repository structure follows this pattern:

```
/HousePrice_Project_<name>_<matric>/
├── app.py                          # Main web application entry point
├── requirements.txt                # Python dependencies
├── HousePrice_hosted_webGUI_link.txt  # Deployment info
├── /model/
│   ├── model_building.ipynb       # Jupyter notebook for model development
│   └── house_price_model.pkl      # Serialized trained model
├── /static/
│   └── style.css                  # CSS styling (optional)
└── /templates/
    └── index.html                 # HTML templates (if using Flask)
```

## Codebase Components

### 1. Model Development (`model/model_building.ipynb`)

**Purpose:** Data preprocessing, model training, and evaluation

**Key Workflows:**
- Load dataset (housing data with features and target prices)
- Data preprocessing:
  - Handle missing values (imputation or removal)
  - Feature selection (identify relevant features)
  - Encode categorical variables (one-hot or label encoding)
  - Feature scaling (standardization/normalization where required)
- Model implementation (one of):
  - Linear Regression
  - Random Forest Regressor
  - Support Vector Machine (SVR)
  - Prophet
- Model evaluation using:
  - MAE (Mean Absolute Error)
  - MSE (Mean Squared Error)
  - RMSE (Root Mean Squared Error)
  - R² (Coefficient of Determination)
- Model persistence (save to disk using joblib or pickle)

**AI Assistant Guidelines:**
- ALWAYS perform exploratory data analysis (EDA) before preprocessing
- Document preprocessing steps with clear comments
- Compare multiple models if requested, showing metrics side-by-side
- Ensure reproducibility with random_state parameters
- Save preprocessing pipeline along with the model if using transformers
- Validate that saved model can be reloaded without errors

### 2. Web Application (`app.py`)

**Purpose:** User interface for model predictions

**Supported Frameworks:**
- Flask + HTML/CSS (traditional web app)
- Streamlit (rapid prototyping)
- FastAPI (API-first approach)
- Gradio (ML-specific UI)
- Django (not recommended for this project)

**Key Workflows:**
- Load trained model from disk
- Accept user input for house features
- Preprocess input to match training data format
- Generate predictions
- Display results to user

**AI Assistant Guidelines:**
- ALWAYS load the model once at startup, not on every request
- Validate user inputs (data types, ranges, required fields)
- Handle errors gracefully (model not found, invalid input, etc.)
- Match input preprocessing to training preprocessing exactly
- Provide clear error messages to users
- Test locally before deploying

### 3. Dependencies (`requirements.txt`)

**Must Include:**
- Web framework (flask, streamlit, fastapi, etc.)
- ML libraries (scikit-learn, pandas, numpy)
- Model persistence (joblib or pickle - usually comes with scikit-learn)
- Any additional libraries used in preprocessing

**AI Assistant Guidelines:**
- Pin major versions to avoid compatibility issues
- Include only necessary dependencies
- Test installation in clean environment if possible
- Consider deployment platform constraints (e.g., Render, PythonAnywhere)

### 4. Deployment Info (`HousePrice_hosted_webGUI_link.txt`)

**Required Contents:**
- Student name
- Matric number
- ML algorithm used
- Model persistence method (Joblib/Pickle)
- Live URL of hosted application
- GitHub repository link

## Development Workflows

### Starting a New ML Project

1. **Data Exploration Phase**
   - Load and inspect dataset
   - Check for missing values, outliers, data types
   - Visualize distributions and relationships
   - Document findings

2. **Preprocessing Phase**
   - Handle missing values (strategy depends on data)
   - Select features (correlation analysis, domain knowledge)
   - Encode categorical variables
   - Scale numerical features if needed
   - Split data (train/test, potentially validation)

3. **Model Development Phase**
   - Start with simple baseline model
   - Implement chosen algorithm(s)
   - Tune hyperparameters
   - Evaluate with multiple metrics
   - Compare models if using multiple approaches

4. **Model Persistence Phase**
   - Save model using joblib or pickle
   - Test reloading model
   - Save preprocessing pipeline if needed
   - Document model metadata (features, version, performance)

5. **Web Application Phase**
   - Choose appropriate framework
   - Implement model loading
   - Create input form matching model features
   - Implement prediction logic
   - Test locally

6. **Deployment Phase**
   - Prepare requirements.txt
   - Test application locally
   - Deploy to chosen platform
   - Verify deployed application works
   - Document deployment URL

### Making Changes to Existing Model

1. Read current model_building.ipynb to understand existing approach
2. If changing preprocessing, ensure app.py is updated accordingly
3. Retrain and save model
4. Test that app.py still works with new model
5. Update documentation if metrics or features change

### Making Changes to Web Application

1. Read current app.py to understand structure
2. Ensure changes don't break model loading
3. Validate that input preprocessing matches model expectations
4. Test locally before committing
5. Redeploy if already deployed

## Key Conventions for AI Assistants

### Code Style

- **Python:** Follow PEP 8 guidelines
- **Naming:** Use descriptive variable names (e.g., `trained_model` not `m`)
- **Comments:** Explain WHY, not WHAT (code should be self-explanatory)
- **Notebooks:** Use markdown cells to document sections
- **Functions:** Keep functions focused and single-purpose

### Model Development

- **Reproducibility:** Set random seeds (random_state=42 is conventional)
- **Data Leakage:** Never use test data for preprocessing decisions
- **Validation:** Use appropriate train/test split (typically 80/20 or 70/30)
- **Feature Engineering:** Document transformations clearly
- **Model Selection:** Justify choice of algorithm
- **Metrics:** Report multiple metrics, explain which is most important

### Web Application

- **Error Handling:** Wrap model prediction in try/except blocks
- **Input Validation:** Check inputs before sending to model
- **User Experience:** Provide clear labels and instructions
- **Performance:** Load model once, not per request
- **Logging:** Log errors and predictions for debugging

### Version Control

- **Commits:** Clear, descriptive commit messages
- **Branch Names:** Use descriptive names (e.g., `feature/add-random-forest`)
- **.gitignore:** Exclude large datasets, __pycache__, .ipynb_checkpoints
- **README:** Keep updated with setup instructions

### Deployment

- **Platform-Specific:**
  - Render.com: Needs requirements.txt, specify start command
  - PythonAnywhere: May need manual dependency installation
  - Streamlit Cloud: Requires requirements.txt, detects streamlit automatically
  - Vercel: Primarily for FastAPI/Flask, needs configuration
- **Testing:** Always test locally before deploying
- **Environment Variables:** Use for sensitive data, not hardcoded
- **Error Pages:** Provide user-friendly error messages

## Common Tasks and How to Handle Them

### Task: "Build a house price prediction model"

1. Check if dataset exists, if not ask user for dataset or location
2. Create model_building.ipynb
3. Perform EDA, preprocessing, model training, evaluation
4. Save model to model/ directory
5. Document model performance

### Task: "Create a web interface"

1. Confirm which framework to use (or choose based on simplicity)
2. Read model to understand required features
3. Create app.py with model loading and prediction
4. Create templates/static files if using Flask
5. Test locally
6. Provide run instructions

### Task: "Deploy the application"

1. Ensure requirements.txt is complete
2. Confirm deployment platform choice
3. Test application locally first
4. Provide deployment instructions for chosen platform
5. Help troubleshoot deployment issues if they arise

### Task: "The model isn't performing well"

1. Read model_building.ipynb to understand current approach
2. Suggest improvements:
   - Better feature engineering
   - Different algorithm
   - Hyperparameter tuning
   - More data or better preprocessing
3. Implement improvements
4. Compare old vs new metrics
5. Save improved model if better

### Task: "Add a new feature to the model"

1. Update preprocessing in notebook
2. Retrain model
3. Update web application input form
4. Update input preprocessing in app.py
5. Test end-to-end
6. Redeploy if needed

## File-Specific Guidelines

### `model/model_building.ipynb`

- **Structure:** Follow data science workflow (import → load → explore → preprocess → train → evaluate → save)
- **Outputs:** Keep cell outputs for documentation, clear before committing if very large
- **Markdown:** Use sections: Data Loading, EDA, Preprocessing, Model Training, Evaluation, Model Persistence
- **Exports:** Final cell should save model and print confirmation

### `app.py`

- **Structure:**
  ```python
  # Imports
  # Load model (at module level, not in function)
  # Define routes/UI
  # Prediction logic
  # Main block
  ```
- **Model Loading:** Do this once when app starts
- **Input Processing:** Match exactly what was done in training
- **Error Handling:** Catch and display errors gracefully

### `requirements.txt`

- **Format:** One dependency per line
- **Versions:** Pin at least major versions (e.g., `scikit-learn>=1.0.0`)
- **Order:** Alphabetical or grouped by purpose (web, ML, utils)
- **Testing:** Install in clean environment to verify

### `templates/index.html` (if using Flask)

- **Forms:** Use proper input types (number for numeric features)
- **Labels:** Clear descriptions of each feature
- **Validation:** HTML5 validation attributes (required, min, max)
- **Styling:** Keep simple and responsive

## Testing Checklist

Before committing code, verify:

- [ ] Model loads without errors
- [ ] Web application runs locally
- [ ] All required features have input fields
- [ ] Prediction returns reasonable values
- [ ] Error handling works (try invalid inputs)
- [ ] requirements.txt includes all dependencies
- [ ] No sensitive data (API keys, passwords) in code
- [ ] Documentation is clear and up-to-date

## Deployment Platforms - Quick Reference

### Render.com
- **Pros:** Free tier, supports multiple frameworks, automatic deployments
- **Setup:** Connect GitHub repo, specify build command and start command
- **Start Command:** `python app.py` or `streamlit run app.py`

### PythonAnywhere.com
- **Pros:** Python-focused, good for Flask apps
- **Setup:** Upload files, install dependencies, configure WSGI
- **Note:** Manual setup required

### Streamlit Cloud
- **Pros:** Optimized for Streamlit, very easy deployment
- **Setup:** Connect GitHub repo, auto-detects Streamlit app
- **Requirements:** Must use Streamlit framework

### Vercel
- **Pros:** Fast, good for FastAPI/Flask APIs
- **Setup:** Requires vercel.json configuration
- **Note:** Better for APIs than full web apps

## Common Issues and Solutions

### Issue: Model file not found
- **Cause:** Incorrect path or model not committed
- **Solution:** Use relative paths, ensure model file exists, check .gitignore

### Issue: Different predictions locally vs deployed
- **Cause:** Different package versions or preprocessing
- **Solution:** Pin dependencies, ensure same preprocessing pipeline

### Issue: App crashes on startup
- **Cause:** Model loading error or missing dependencies
- **Solution:** Check logs, verify requirements.txt, test model loading separately

### Issue: Invalid input errors
- **Cause:** Input not preprocessed correctly
- **Solution:** Match preprocessing exactly to training (scaling, encoding, etc.)

### Issue: Slow predictions
- **Cause:** Model loading on every request
- **Solution:** Load model once at startup, not in prediction function

## Best Practices for AI Assistants

1. **Read Before Writing:** Always read existing code before modifying
2. **Understand Context:** Check what's already implemented
3. **Test Locally:** Verify changes work before committing
4. **Document Changes:** Clear commit messages and code comments
5. **Follow Patterns:** Match existing code style and structure
6. **Validate Inputs:** Never trust user input without validation
7. **Handle Errors:** Graceful error handling with user-friendly messages
8. **Keep It Simple:** Avoid over-engineering, focus on requirements
9. **Security First:** No hardcoded credentials, validate all inputs
10. **Performance Matters:** Efficient code, load resources once

## Project-Specific Notes

- **Deadline Awareness:** This is a coursework project with deadlines
- **Academic Integrity:** Provide guidance and code, but explain the why
- **Documentation:** Clear documentation helps grading and understanding
- **Submission Format:** Follow exact structure specified in requirements
- **Deployment Required:** Application must be accessible via URL
- **Completeness:** All parts (model, app, deployment) must work together

## Resources

- **scikit-learn:** https://scikit-learn.org/
- **Flask:** https://flask.palletsprojects.com/
- **Streamlit:** https://streamlit.io/
- **FastAPI:** https://fastapi.tiangolo.com/
- **Deployment Guides:** Check platform-specific documentation

## Maintenance Notes

**Last Updated:** 2026-01-22
**Repository State:** New/Empty - awaiting project implementation
**Next Steps:** Implement house price prediction model and web interface

---

**For AI Assistants:** This document should be your first reference when working on this repository. Follow the guidelines, maintain the structure, and prioritize code quality and user experience.
