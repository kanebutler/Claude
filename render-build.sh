# Build command
pip install --upgrade pip setuptools wheel && pip install -r requirements.txt

# For API service:
# Start command: uvicorn src.api.main:app --host 0.0.0.0 --port $PORT

# For Web UI service:
# Start command: streamlit run src/web/app.py --server.port $PORT --server.address 0.0.0.0
