# 🚀 Vercel Deployment Guide

## Quick Deployment Steps

### Step 1: Prepare Your Repository

Your code is already configured for Vercel deployment! The following files are in place:
- ✅ `vercel.json` - Vercel configuration
- ✅ `app.py` - Flask application
- ✅ `requirements.txt` - Python dependencies
- ✅ `templates/index.html` - HTML template
- ✅ `static/style.css` - CSS styling

### Step 2: Deploy to Vercel

#### Option A: Using Vercel Website (Easiest)

1. **Go to Vercel**
   - Visit: https://vercel.com
   - Click "Sign Up" or "Login"
   - Sign in with your GitHub account

2. **Import Project**
   - Click "Add New..." → "Project"
   - Select "Import Git Repository"
   - Find and select: `Oluwanifemi77/AI-PROJECTS-`

3. **Configure Project**
   - Framework Preset: **Other**
   - Root Directory: `HousePrice_Project_Oluwanifemi_MATRICNO`
   - Build Command: Leave empty
   - Output Directory: Leave empty
   - Install Command: `pip install -r requirements.txt`

4. **Environment Variables** (Not needed for this project)
   - Click "Deploy"

5. **Get Your URL**
   - After deployment completes (2-3 minutes)
   - Copy the deployment URL (e.g., `https://your-project.vercel.app`)
   - Update `HousePrice_hosted_webGUI_link.txt` with this URL

#### Option B: Using Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **Navigate to Project Directory**
   ```bash
   cd HousePrice_Project_Oluwanifemi_MATRICNO
   ```

3. **Login to Vercel**
   ```bash
   vercel login
   ```

4. **Deploy**
   ```bash
   vercel
   ```
   - Follow the prompts
   - Select your scope
   - Confirm deployment
   - Copy the provided URL

5. **Production Deployment**
   ```bash
   vercel --prod
   ```

### Step 3: Verify Deployment

1. **Open the URL** in your browser
2. **Test the application**:
   - Enter sample values in the form
   - Click "Predict House Price"
   - Verify you see a prediction result

### Step 4: Update Submission File

Edit `HousePrice_hosted_webGUI_link.txt`:
- Add your Vercel deployment URL
- Add your full name
- Add your matric number

## Troubleshooting

### Issue: Build Failed

**Solution**: Check the build logs in Vercel dashboard
- Most common: Missing dependencies in requirements.txt
- Fix: Add missing package and redeploy

### Issue: 404 Error

**Solution**: Verify vercel.json configuration
- Ensure routes are correctly configured
- Check that app.py is in the root directory

### Issue: Import Errors

**Solution**: Verify all model files are present
- Check that .pkl files are in the model/ directory
- Ensure model files are committed to Git

### Issue: Slow Loading

**Solution**: Vercel serverless functions have cold starts
- First request may take 5-10 seconds
- Subsequent requests will be faster

## Testing Locally

Before deploying, test locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# Open browser to http://localhost:5000
```

## Important Notes

1. **Model Files**: Ensure all .pkl files are committed to Git
2. **File Paths**: All paths in code are relative (already configured)
3. **Free Tier**: Vercel free tier is sufficient for this project
4. **Custom Domain**: Optional - you can add a custom domain in Vercel settings

## Deployment Checklist

- [ ] All code committed and pushed to GitHub
- [ ] Vercel account created and linked to GitHub
- [ ] Project imported and deployed on Vercel
- [ ] Deployment URL tested and working
- [ ] URL added to HousePrice_hosted_webGUI_link.txt
- [ ] Full name and matric number updated in submission file

## Project URL Format

Your final URL will look like:
```
https://ai-projects-<random-id>.vercel.app
```

Or with custom domain:
```
https://house-price-predictor.vercel.app
```

## Support

If you encounter issues:
1. Check Vercel deployment logs
2. Verify all files are committed to Git
3. Review the Vercel documentation: https://vercel.com/docs

---

**Estimated Deployment Time**: 2-3 minutes
**Platform**: Vercel (Free Tier)
**Framework**: Flask + Python
**Status**: ✅ Ready to Deploy
