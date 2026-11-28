"""
Entry point for uv run:
    uv run main.py
Runs the BookMyShow AI Agent local application.
"""
from app import *

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.api:app", host="127.0.0.1", port=8000, reload=True)
