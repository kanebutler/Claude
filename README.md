# 🗺️ Google Maps Scraper

A comprehensive, production-ready tool for extracting business data from Google Maps. Features a powerful CLI, intuitive web interface, and RESTful API.

## ⚡ Features

- **🔍 Flexible Search**: Search by category, location, coordinates, or Place ID
- **📊 Rich Data Extraction**: 40+ fields including ratings, reviews, hours, photos, and more
- **💾 Multiple Export Formats**: CSV, Excel (XLSX), JSON, and JSONL
- **🖥️ Three Interfaces**: CLI, Web UI (Streamlit), and REST API (FastAPI)
- **⚙️ Configurable**: Rate limiting, proxy support, custom delays
- **🔄 Bulk Operations**: Process multiple queries in parallel
- **🎯 Smart Filtering**: Filter by rating, reviews, website, phone, and more
- **🐳 Docker Support**: Easy deployment with Docker Compose

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [CLI Usage](#cli-usage)
- [Web UI](#web-ui)
- [API](#api)
- [Data Fields](#data-fields)
- [Configuration](#configuration)
- [Docker Deployment](#docker-deployment)
- [Examples](#examples)
- [Legal Disclaimer](#legal-disclaimer)

## 🚀 Installation

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Install Dependencies

```bash
# Clone the repository
git clone <repository-url>
cd google-maps-scraper

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your preferences
nano .env
```

## ⚡ Quick Start

### CLI Quick Start

```bash
# Simple search
python cli.py search "restaurants" --location "New York, NY" --limit 20

# Search with filters
python cli.py search "hotels" --location "Los Angeles" --min-rating 4.0 --has-website

# Export to Excel
python cli.py search "coffee shops" --location "Seattle" --output results.xlsx --format xlsx
```

### Web UI Quick Start

```bash
# Launch web interface
streamlit run src/web/app.py
```

Navigate to `http://localhost:8501` in your browser.

### API Quick Start

```bash
# Start API server
uvicorn src.api.main:app --reload

# API docs available at:
# http://localhost:8000/docs
```

## 🖥️ CLI Usage

### Basic Search

```bash
python cli.py search QUERY --location LOCATION [OPTIONS]
```

**Arguments:**
- `QUERY`: Search query (e.g., "restaurants", "dentists", "gyms")

**Options:**
- `--location, -l`: Location to search (city, address, coordinates)
- `--limit, -n`: Maximum number of results (default: 20)
- `--output, -o`: Output file path
- `--format, -f`: Export format (csv, xlsx, json, jsonl)
- `--min-rating`: Minimum rating filter (0-5)
- `--has-website`: Only include places with websites
- `--has-phone`: Only include places with phone numbers
- `--delay`: Delay between requests in seconds
- `--proxy`: Proxy URL or file path
- `--verbose, -v`: Enable verbose logging
- `--display/--no-display`: Show/hide results in terminal

### Get Place by ID

```bash
python cli.py place --id PLACE_ID [OPTIONS]
```

**Options:**
- `--id`: Google Place ID (required)
- `--output, -o`: Output file path
- `--format, -f`: Export format

### Bulk Search

```bash
python cli.py bulk --input FILE --output OUTPUT [OPTIONS]
```

**Options:**
- `--input, -i`: Input file (CSV or TXT)
- `--output, -o`: Output directory or file
- `--format, -f`: Export format
- `--limit, -n`: Max results per query

**Input File Formats:**

CSV:
```csv
query,location
restaurants,New York
hotels,Los Angeles
coffee shops,Seattle
```

TXT:
```
restaurants|New York
hotels|Los Angeles
coffee shops|Seattle
```

### Examples

```bash
# Search restaurants in NYC, export to CSV
python cli.py search "restaurants" --location "New York, NY" --limit 100 --output nyc_restaurants.csv

# Search 4+ star hotels with websites
python cli.py search "hotels" --location "Miami, FL" --min-rating 4.0 --has-website --output miami_hotels.xlsx --format xlsx

# Bulk search from file
python cli.py bulk --input queries.csv --output results/ --format json

# Get specific place details
python cli.py place --id "ChIJN1t_tDeuEmsRUsoyG83frY4" --output place.json

# Search with proxy
python cli.py search "gyms" --location "Boston" --proxy "http://proxy.example.com:8080"
```

## 🌐 Web UI

### Launch Web Interface

```bash
streamlit run src/web/app.py
```

### Features

- **Interactive Search**: User-friendly search form with advanced filters
- **Results Table**: Sortable, filterable results display
- **Export Options**: Download results as CSV, Excel, or JSON
- **Search History**: Track previous searches
- **Real-time Progress**: Visual feedback during scraping

### Screenshots

```
┌─────────────────────────────────────────────────────────┐
│  🗺️ Google Maps Scraper                                │
├─────────────────────────────────────────────────────────┤
│  Search: [restaurants    ] Location: [New York, NY]    │
│  🎯 Advanced Filters ▼                                  │
│  [🔍 Search]                                            │
├─────────────────────────────────────────────────────────┤
│  📊 Results (150 found)      [CSV] [XLSX] [JSON]       │
│  ┌─────────────────────────────────────────────────┐   │
│  │ Name          │ Rating │ Reviews │ Phone       │   │
│  │ Restaurant A  │ 4.5⭐  │ 1,234   │ 555-1234    │   │
│  │ Restaurant B  │ 4.2⭐  │ 856     │ 555-5678    │   │
│  └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

## 🔌 API

### Start API Server

```bash
uvicorn src.api.main:app --host 0.0.0.0 --port 8000
```

### API Documentation

Interactive API docs: `http://localhost:8000/docs`

### Endpoints

#### POST /api/v1/search

Search for places.

**Request:**
```json
{
  "query": "restaurants",
  "location": "New York, NY",
  "limit": 20,
  "filters": {
    "min_rating": 4.0,
    "has_website": true
  }
}
```

**Response:**
```json
{
  "query": "restaurants",
  "location": "New York, NY",
  "total": 20,
  "places": [...],
  "timestamp": "2025-12-27T10:30:00Z"
}
```

#### GET /api/v1/place/{place_id}

Get place details by ID.

**Response:**
```json
{
  "place": {
    "name": "Restaurant Name",
    "place_id": "ChIJ...",
    "rating": 4.5,
    ...
  }
}
```

#### POST /api/v1/bulk

Start bulk search job.

**Request:**
```json
{
  "queries": ["restaurants NYC", "hotels LA"],
  "limit_per_query": 20,
  "format": "json"
}
```

**Response:**
```json
{
  "job_id": "uuid-string",
  "status": "pending",
  "total_queries": 2,
  "created_at": "2025-12-27T10:30:00Z"
}
```

#### GET /api/v1/status/{job_id}

Check job status.

#### GET /api/v1/export/{job_id}?format=json

Export job results.

### cURL Examples

```bash
# Search
curl -X POST "http://localhost:8000/api/v1/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "restaurants", "location": "NYC", "limit": 10}'

# Get place
curl "http://localhost:8000/api/v1/place/ChIJ..."

# Bulk search
curl -X POST "http://localhost:8000/api/v1/bulk" \
  -H "Content-Type: application/json" \
  -d '{"queries": ["restaurants NYC", "hotels LA"]}'
```

## 📊 Data Fields

The scraper extracts 40+ fields for each business:

### Basic Information
- Business name
- Business category/type
- Subtypes (all categories)
- Description
- Place ID, Google ID, CID, KGMID

### Location
- Full address
- Street, city, state, postal code, country
- Latitude & longitude coordinates
- Timezone
- Plus code (Open Location Code)
- Parent location

### Contact
- Phone number
- Website URL

### Ratings & Reviews
- Overall rating (1-5 stars)
- Total review count
- Reviews breakdown by star (1-5)
- Reviews page URL

### Business Details
- Business status (operational, closed, etc.)
- Verified/claimed status
- Working hours (structured by day)
- Price range
- Popular times
- Typical time spent

### Media
- Main photo URL
- Photo count
- Logo URL
- Street View URL

### Links & Actions
- Google Maps URL
- Menu link
- Reservation links
- Order links
- Booking/appointment links

### Attributes
- Women-owned
- LGBTQ+ friendly
- Wheelchair accessible
- And more...

## ⚙️ Configuration

### Environment Variables

Create a `.env` file (see `.env.example`):

```bash
# Scraping
DEFAULT_DELAY=3.0          # Delay between requests (seconds)
MAX_RETRIES=3              # Max retry attempts
TIMEOUT=30                 # Request timeout (seconds)
REQUESTS_PER_MINUTE=20     # Rate limit

# Proxy
USE_PROXY=false
PROXY_URL=                 # Single proxy URL
PROXY_LIST_FILE=           # File with proxy list

# Output
OUTPUT_DIRECTORY=./output
DEFAULT_OUTPUT_FORMAT=csv

# API
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# Web UI
WEB_UI_PORT=8501
WEB_UI_HOST=0.0.0.0
```

### Rate Limiting

The scraper includes intelligent rate limiting to avoid detection:

- Configurable requests per minute
- Random delays between requests (2-5 seconds)
- Exponential backoff on failures
- User-agent rotation

### Proxy Support

```bash
# Single proxy
python cli.py search "query" --proxy "http://proxy:port"

# Proxy list file (one per line)
python cli.py search "query" --proxy proxies.txt
```

## 🐳 Docker Deployment

### Using Docker Compose

```bash
# Build and start all services
docker-compose up -d

# Services:
# - API: http://localhost:8000
# - Web UI: http://localhost:8501
```

### Using Docker

```bash
# Build image
docker build -t gmaps-scraper .

# Run CLI
docker run gmaps-scraper python cli.py search "restaurants" --location "NYC"

# Run API
docker run -p 8000:8000 gmaps-scraper uvicorn src.api.main:app --host 0.0.0.0

# Run Web UI
docker run -p 8501:8501 gmaps-scraper streamlit run src/web/app.py
```

## 🧪 Testing

```bash
# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=src --cov-report=html
```

## 📁 Project Structure

```
google-maps-scraper/
├── src/
│   ├── scraper/          # Core scraping logic
│   │   ├── models.py     # Data models
│   │   ├── google_maps.py # Main scraper
│   │   ├── parser.py     # HTML/JSON parsing
│   │   └── search.py     # Search queries
│   ├── api/              # FastAPI application
│   ├── web/              # Streamlit web UI
│   ├── exporters/        # Export modules
│   └── utils/            # Utilities
├── cli.py                # CLI interface
├── config.py             # Configuration
├── requirements.txt      # Dependencies
├── Dockerfile            # Docker image
├── docker-compose.yml    # Docker services
└── README.md            # This file
```

## 🔧 Development

```bash
# Install dev dependencies
pip install -r requirements.txt

# Format code
black .

# Lint
flake8 .

# Type checking
mypy src/
```

## ⚠️ Legal Disclaimer

**IMPORTANT:** This tool is provided for **educational purposes only**.

- This scraper should be used **responsibly** and in compliance with Google's Terms of Service
- Web scraping may violate Google's ToS - use at your own risk
- Implement appropriate rate limiting and delays
- Respect robots.txt and rate limits
- Consider using official Google Places API for production use
- The authors are not responsible for misuse of this tool

### Recommended Practices

1. **Use rate limiting**: Don't overwhelm servers (default: 20 req/min)
2. **Add delays**: Random delays between requests (default: 2-5 seconds)
3. **Respect robots.txt**: Check and comply with robot exclusion standards
4. **Use for research**: Educational and research purposes only
5. **Consider alternatives**: Use official APIs when possible

## 📄 License

This project is provided as-is for educational purposes. Use responsibly.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For issues and questions:
- Open an issue on GitHub
- Check existing documentation
- Review API docs at `/docs`

## 🙏 Acknowledgments

- Built with Python, FastAPI, Streamlit, and Typer
- Uses httpx for async HTTP requests
- Selectolax for fast HTML parsing
- Pydantic for data validation

---

**Remember**: Always scrape responsibly and ethically! 🌟
