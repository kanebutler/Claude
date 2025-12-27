#!/usr/bin/env python3
"""Simple health check script to verify the app can start."""

import sys

try:
    # Test basic imports
    print("Testing imports...")
    from src.api.main import app
    from src.scraper.models import Place
    from config import settings

    print("✓ All imports successful")
    print(f"✓ Settings loaded: {settings.API_HOST}:{settings.API_PORT}")
    print(f"✓ FastAPI app created: {app.title}")
    print("\n✅ Health check passed!")
    sys.exit(0)

except Exception as e:
    print(f"\n❌ Health check failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
