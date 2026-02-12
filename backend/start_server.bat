@echo off
echo Starting Todo API Server...
python -m uvicorn main:app --reload
pause