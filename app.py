"""
ShowPulse - Run the entire application locally with a single command:
    python app.py
"""
import os
import sys

# Ensure project root is in sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import uvicorn
except ImportError:
    print("=" * 60)
    print("⚠️ Missing required dependencies to run the app.")
    print("Please install them first by running:")
    print("    pip install -r requirements.txt")
    print("=" * 60)
    sys.exit(1)

if __name__ == "__main__":
    port = 8000
    host = "127.0.0.1"
    url = f"http://{host}:{port}"
    print("=" * 60)
    print(f"🎬 Running ShowPulse (BookMyShow) Locally on: {url}")
    print("=" * 60)
    print("• Browser UI: http://127.0.0.1:8000")
    print("• REST Docs:  http://127.0.0.1:8000/docs")
    print("=" * 60)

    uvicorn.run("backend.api:app", host=host, port=port, reload=True)
