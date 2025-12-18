# Step-by-Step Commands to Run the Application

## Step 1: Setup Backend Environment Variables

First, you need to add your API keys to the `.env` file:

```powershell
# Navigate to backend directory
cd D:\Downloads\SanchAI\backend

# Edit the .env file (replace with your actual API keys)
# You can use notepad or any text editor:
notepad .env
```

In the `.env` file, replace the placeholder values:
```
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
OPENWEATHER_API_KEY=your-actual-openweather-key-here
```

## Step 2: Start the Backend Server

Open a **new terminal/PowerShell window** and run:

```powershell
# Navigate to backend
cd D:\Downloads\SanchAI\backend

# Run the backend server
python main.py
```

You should see output like:
```
INFO:     Started server process
INFO:     Waiting for application startup.
Agent initialized successfully
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Keep this terminal window open!**

## Step 3: Start the Frontend Server

Open **another new terminal/PowerShell window** and run:

```powershell
# Navigate to frontend
cd D:\Downloads\SanchAI\frontend

# Start the React development server
npm start
```

The browser should automatically open to `http://localhost:3000`

**Keep this terminal window open too!**

## Step 4: Test the Application

1. Open your browser to `http://localhost:3000`
2. Type a weather query like: "What's the weather in Pune?"
3. Click "Send"
4. You should see the weather response!

## Troubleshooting Common Errors

### Error: "OPENROUTER_API_KEY environment variable is not set"
- **Solution**: Make sure you've added your actual API key to `backend/.env` file
- Check that the file is named exactly `.env` (not `.env.txt`)

### Error: "ModuleNotFoundError: No module named 'xxx'"
- **Solution**: Install dependencies:
  ```powershell
  cd D:\Downloads\SanchAI\backend
  pip install -r requirements.txt
  ```

### Error: "Port 8000 already in use"
- **Solution**: Either stop the process using port 8000, or change the port in `main.py`:
  ```python
  uvicorn.run(app, host="0.0.0.0", port=8001)  # Change to 8001
  ```

### Error: "Cannot find module 'react'"
- **Solution**: Install frontend dependencies:
  ```powershell
  cd D:\Downloads\SanchAI\frontend
  npm install
  ```

### Backend starts but agent initialization fails
- Check that your OpenRouter API key is valid
- Make sure you have credits/balance on OpenRouter
- Check the error message in the terminal for details

### Weather API errors
- Verify your OpenWeatherMap API key is correct
- Make sure the API key is activated (may take a few minutes after signup)
- Check that you haven't exceeded the free tier limits

