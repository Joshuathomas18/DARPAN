# Project DARPAN - Deployment Guide

## Quick Deploy: Streamlit Cloud (Recommended)

### Step 1: Prepare Your Repository
1. Make sure all files are in a Git repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. Push to GitHub:
   ```bash
   git remote add origin https://github.com/yourusername/your-repo-name.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click "New app"
4. Select:
   - **Repository**: Your GitHub repo
   - **Branch**: `main`
   - **Main file**: `app.py`
5. Click "Deploy"
6. Your app will be live at: `https://your-app-name.streamlit.app`

### Step 3: Ensure Data File is Available
- Make sure `dashboard_master.csv` is in your repository
- Or update the code to load data from a URL/cloud storage

---

## Alternative: Deploy with Docker

### Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build and Run
```bash
docker build -t project-darpan .
docker run -p 8501:8501 project-darpan
```

### Deploy to Cloud
- **AWS**: Use ECS, EC2, or App Runner
- **Google Cloud**: Use Cloud Run
- **Azure**: Use Container Instances
- **Heroku**: Use Container Registry

---

## Alternative: Deploy on Heroku

### 1. Create Procfile
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

### 2. Create setup.sh
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
port = $PORT\n\
enableCORS = false\n\
headless = true\n\
\n\
" > ~/.streamlit/config.toml
```

### 3. Deploy
```bash
heroku create your-app-name
git push heroku main
```

---

## Important Notes

### Data File Location
- **Option A**: Include `dashboard_master.csv` in your repository
- **Option B**: Store in cloud storage (S3, Google Cloud Storage) and load via URL
- **Option C**: Generate on first run (not recommended for production)

### Environment Variables
If you need API keys or secrets:
1. Add to Streamlit Cloud: Settings → Secrets
2. Access in code: `st.secrets["api_key"]`

### File Size Limits
- Streamlit Cloud: 1GB per app
- Make sure `dashboard_master.csv` is under size limits
- Consider compressing or using cloud storage for large files

---

## Testing Locally Before Deploy

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Visit: http://localhost:8501

---

## Troubleshooting

### Issue: App crashes on startup
- Check that `dashboard_master.csv` exists
- Verify all dependencies in `requirements.txt`
- Check Streamlit Cloud logs

### Issue: Data not loading
- Ensure CSV file is in repository root
- Check file path in `load_data()` function
- Verify file encoding (UTF-8)

### Issue: Slow loading
- Consider caching data more aggressively
- Use `@st.cache_data(ttl=3600)` for data that doesn't change often
