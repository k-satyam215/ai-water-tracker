#!/bin/sh

echo "Starting FastAPI..."
uvicorn src.api:app --host 0.0.0.0 --port 8000 &

echo "Starting Streamlit..."
streamlit run dashboard.py --server.port 8501 --server.address 0.0.0.0