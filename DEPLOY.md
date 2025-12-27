# Deployment Guide

## Deploying to Render

Render is the recommended platform for deploying this application. It supports both the API and Web UI.

### Option 1: Using Blueprint (render.yaml) - Recommended ✅

1. **Fork or push this repository to GitHub**

2. **Go to [Render Dashboard](https://dashboard.render.com/)**

3. **Click "New" → "Blueprint"**

4. **Connect your GitHub repository**
   - Select the repository: `kanebutler/Claude`
   - Select branch: `claude/google-maps-scraper-l8MSI`

5. **Render will automatically:**
   - Deploy the API service on a URL like: `https://gmaps-scraper-api.onrender.com`
   - Deploy the Web UI on a URL like: `https://gmaps-scraper-web.onrender.com`

6. **Configure environment variables (optional):**
   - In each service → Environment tab
   - Add any custom settings from `.env.example`

### Option 2: Manual Deployment

#### Deploy API Service

1. **New Web Service**
   - Name: `gmaps-scraper-api`
   - Environment: `Python 3`
   - Branch: `claude/google-maps-scraper-l8MSI`

2. **Build & Start Commands:**
   ```bash
   # Build Command
   pip install --upgrade pip setuptools wheel && pip install -r requirements.txt

   # Start Command
   uvicorn src.api.main:app --host 0.0.0.0 --port $PORT
   ```

3. **Environment Variables:**
   - `PYTHON_VERSION=3.11.0`
   - Add others from `.env.example` as needed

#### Deploy Web UI Service

1. **New Web Service**
   - Name: `gmaps-scraper-web`
   - Environment: `Python 3`
   - Branch: `claude/google-maps-scraper-l8MSI`

2. **Build & Start Commands:**
   ```bash
   # Build Command
   pip install --upgrade pip setuptools wheel && pip install -r requirements.txt

   # Start Command
   streamlit run src/web/app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true
   ```

3. **Environment Variables:**
   - `PYTHON_VERSION=3.11.0`

## Deploying to Railway

1. **Install Railway CLI or use Dashboard**
   ```bash
   npm install -g @railway/cli
   railway login
   ```

2. **Deploy from CLI:**
   ```bash
   railway init
   railway up
   ```

3. **Or use Railway Dashboard:**
   - New Project → Deploy from GitHub
   - Select repository and branch
   - Railway auto-detects Python and uses Dockerfile

## Deploying to Fly.io

1. **Install Fly CLI:**
   ```bash
   curl -L https://fly.io/install.sh | sh
   fly auth login
   ```

2. **Initialize and deploy:**
   ```bash
   fly launch
   fly deploy
   ```

## Deploying to Google Cloud Run

```bash
# Build and push to Google Container Registry
gcloud builds submit --tag gcr.io/PROJECT-ID/gmaps-scraper

# Deploy API
gcloud run deploy gmaps-scraper-api \
  --image gcr.io/PROJECT-ID/gmaps-scraper \
  --platform managed \
  --port 8000 \
  --command uvicorn \
  --args "src.api.main:app,--host,0.0.0.0,--port,8000"

# Deploy Web UI
gcloud run deploy gmaps-scraper-web \
  --image gcr.io/PROJECT-ID/gmaps-scraper \
  --platform managed \
  --port 8501 \
  --command streamlit \
  --args "run,src/web/app.py,--server.port,8501,--server.address,0.0.0.0"
```

## Deploying to AWS (ECS/Fargate)

Use the provided `Dockerfile` and `docker-compose.yml` with AWS ECS.

## Local Docker Deployment

```bash
# Using Docker Compose (easiest)
docker-compose up -d

# Or build and run manually
docker build -t gmaps-scraper .

# Run API
docker run -p 8000:8000 -e PORT=8000 gmaps-scraper \
  uvicorn src.api.main:app --host 0.0.0.0 --port 8000

# Run Web UI
docker run -p 8501:8501 -e PORT=8501 gmaps-scraper \
  streamlit run src/web/app.py --server.port 8501 --server.address 0.0.0.0
```

## Environment Variables

Copy `.env.example` to `.env` and configure:

```bash
# Scraping Settings
DEFAULT_DELAY=3.0
MAX_RETRIES=3
REQUESTS_PER_MINUTE=20

# Output
OUTPUT_DIRECTORY=./output

# API (Render sets PORT automatically)
API_HOST=0.0.0.0
# API_PORT is set by $PORT on Render

# For production, consider:
USE_PROXY=true
PROXY_URL=your-proxy-url
```

## Troubleshooting

### Build Fails on Render

1. **Check Python version:**
   - Ensure `PYTHON_VERSION=3.11.0` is set
   - Or create `runtime.txt` with `3.11`

2. **Pandas/numpy build errors:**
   - Upgrade pip first: `pip install --upgrade pip setuptools wheel`
   - This is in the build commands above

3. **Out of memory:**
   - Free tier has limited RAM
   - Consider upgrading plan or reducing dependencies

### Service Won't Start

1. **Check port binding:**
   - Use `$PORT` environment variable (Render sets this)
   - Don't hardcode port 8000 or 8501

2. **Check logs:**
   - Render Dashboard → Service → Logs
   - Look for Python import errors or missing dependencies

### Streamlit Issues

1. **Add headless mode:**
   ```bash
   streamlit run src/web/app.py --server.headless true
   ```

2. **CORS errors:**
   - Streamlit handles this automatically
   - For API, CORS is already configured in `src/api/main.py`

## Health Checks

- **API Health:** `https://your-api-url.onrender.com/api/v1/health`
- **API Docs:** `https://your-api-url.onrender.com/docs`
- **Web UI:** Access directly via Render URL

## Cost Estimates

### Render Free Tier
- ✅ 750 hours/month free
- ✅ Auto-sleep after inactivity
- ✅ Good for development/demo

### Render Paid
- $7/month for Starter plan
- Always-on services
- Better performance

### Railway
- $5/month of free credits
- Pay-as-you-go after that

### Fly.io
- Generous free tier
- $1.94/month for small apps

## Production Recommendations

1. **Use environment variables** for all sensitive config
2. **Enable logging** to track scraping activity
3. **Set up monitoring** (Render provides basic metrics)
4. **Use a real database** instead of in-memory job storage
5. **Add authentication** to protect your API
6. **Respect rate limits** - don't get your IP blocked
7. **Consider using official Google Places API** for production

## Need Help?

- Render: https://render.com/docs
- Railway: https://docs.railway.app
- Fly.io: https://fly.io/docs
- Project Issues: GitHub Issues
