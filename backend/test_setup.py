"""
Quick test script to verify your setup before running the main application.
Run this to check if everything is configured correctly.
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 50)
print("SETUP VERIFICATION")
print("=" * 50)

# Check Python version
import sys
print(f"\n[OK] Python version: {sys.version.split()[0]}")

# Check dependencies
try:
    import fastapi
    print(f"[OK] FastAPI installed: {fastapi.__version__}")
except ImportError:
    print("[ERROR] FastAPI not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    import langchain
    print(f"[OK] LangChain installed: {langchain.__version__}")
except ImportError:
    print("[ERROR] LangChain not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

try:
    import langchain_openai
    print("[OK] langchain-openai installed")
except ImportError:
    print("[ERROR] langchain-openai not installed. Run: pip install -r requirements.txt")
    sys.exit(1)

# Check API keys
print("\n" + "=" * 50)
print("API KEYS CHECK")
print("=" * 50)

openrouter_key = os.getenv("OPENROUTER_API_KEY")
openweather_key = os.getenv("OPENWEATHER_API_KEY")

if openrouter_key and openrouter_key != "your_openrouter_api_key_here":
    print("[OK] OPENROUTER_API_KEY is set")
else:
    print("[ERROR] OPENROUTER_API_KEY is missing or not configured")
    print("  Please edit backend/.env and add your OpenRouter API key")
    print("  Get it from: https://openrouter.ai/")

if openweather_key and openweather_key != "your_openweather_api_key_here":
    print("[OK] OPENWEATHER_API_KEY is set")
else:
    print("[ERROR] OPENWEATHER_API_KEY is missing or not configured")
    print("  Please edit backend/.env and add your OpenWeatherMap API key")
    print("  Get it from: https://openweathermap.org/api")

# Test imports
print("\n" + "=" * 50)
print("CODE IMPORTS CHECK")
print("=" * 50)

try:
    from tools import get_weather
    print("[OK] tools.py imports successfully")
except Exception as e:
    print(f"[ERROR] Error importing tools.py: {e}")

try:
    from agent import create_agent
    print("[OK] agent.py imports successfully")
except Exception as e:
    print(f"[ERROR] Error importing agent.py: {e}")

try:
    from main import app
    print("[OK] main.py imports successfully")
except Exception as e:
    print(f"[ERROR] Error importing main.py: {e}")

print("\n" + "=" * 50)
if (openrouter_key and openrouter_key != "your_openrouter_api_key_here" and
    openweather_key and openweather_key != "your_openweather_api_key_here"):
    print("[SUCCESS] All checks passed! You can now run: python main.py")
else:
    print("[WARNING] Please configure your API keys in backend/.env file")
print("=" * 50)

