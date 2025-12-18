# Quick Setup Guide

## Backend Setup

1. Navigate to `backend/` directory
2. Create a virtual environment: `python -m venv venv`
3. Activate it: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file with:
   ```
   OPENROUTER_API_KEY=your_key_here
   OPENWEATHER_API_KEY=your_key_here
   ```
6. Run: `python main.py` or `uvicorn main:app --reload`

## Frontend Setup

1. Navigate to `frontend/` directory
2. Install dependencies: `npm install`
3. Run: `npm start`

## Get API Keys

- **OpenRouter**: https://openrouter.ai/ (Sign up and get API key)
- **OpenWeatherMap**: https://openweathermap.org/api (Free tier available)

