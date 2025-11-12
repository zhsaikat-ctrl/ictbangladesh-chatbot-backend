# ============================================
# Auto Start FastAPI Server (ICTBangladesh Chatbot)
# ============================================

# Show banner
Write-Host ""
Write-Host "🚀 Starting ICTBangladesh Chatbot (FastAPI + Ollama + PostgreSQL)" -ForegroundColor Cyan
Write-Host "==============================================================="
Write-Host ""

# Step 1: Move to backend folder
Set-Location "D:\chatbot\ictbangladesh-chatbot\backend"

# Step 2: Activate virtual environment
Write-Host "✅ Activating virtual environment..." -ForegroundColor Yellow
& ".\.venv\Scripts\Activate.ps1"

# Step 3: Run server
Write-Host "🔥 Launching FastAPI server on http://127.0.0.1:8000 ..." -ForegroundColor Green
python -m uvicorn app.main:app --reload --port 8000
