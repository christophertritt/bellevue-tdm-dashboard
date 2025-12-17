#!/bin/bash
echo "🚀 Starting Bellevue TDM Data Explorer..."
echo "📊 Dashboard will open automatically"
echo ""
streamlit run tdm_visualization_app.py --server.port 8501 --server.headless true
