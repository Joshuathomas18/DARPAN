# Deployment Checklist for Project DARPAN

## ✅ Pre-Deployment Checklist

### 1. Files in Repository
Make sure these files are committed:
- ✅ `app.py` - Main dashboard
- ✅ `dashboard_master.csv` - Data file (REQUIRED)
- ✅ `requirements.txt` - Dependencies
- ✅ `create_dashboard_master.py` - Data generation script (optional, for reference)

### 2. Verify CSV is Committed
```bash
git ls-files | grep dashboard_master.csv
```
Should show: `dashboard_master.csv`

### 3. Test Locally First
```bash
streamlit run app.py
```
Make sure the app loads without errors.

---

## 🚀 Streamlit Cloud Deployment

### Step 1: Push to GitHub
```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

### Step 2: Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io/
2. Sign in with GitHub
3. Click "New app"
4. Select:
   - **Repository**: Your repo name
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. Click "Deploy"

### Step 3: Verify Deployment
- App should load without "Data File Missing" error
- If you see the error, check:
  - Is `dashboard_master.csv` in the repository? (Check GitHub web interface)
  - Is the file size under 1GB? (Streamlit Cloud limit)
  - Check the deployment logs for errors

---

## 🔧 Troubleshooting

### Issue: "dashboard_master.csv not found" on Streamlit Cloud

**Solution 1: Verify File is in Repo**
```bash
# Check if file is tracked
git ls-files dashboard_master.csv

# If not, add and commit
git add dashboard_master.csv
git commit -m "Add dashboard_master.csv"
git push origin main
```

**Solution 2: Check File Size**
- Streamlit Cloud has a 1GB limit per app
- If `dashboard_master.csv` is too large, consider:
  - Compressing the data
  - Using cloud storage (S3, GCS) and loading via URL
  - Sampling the data for demo purposes

**Solution 3: Regenerate on First Run**
The app will try to auto-generate the CSV if:
- `create_dashboard_master.py` is in the repo
- Source data files (`omni_analysis_results.csv` or `dashboard_ready_master.csv`) are available

---

## 📝 Current Status

✅ `dashboard_master.csv` is committed (28,956 rows)
✅ All code files are committed
✅ Requirements.txt is up to date

**You're ready to deploy!** Just push to GitHub and deploy on Streamlit Cloud.
