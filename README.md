# Weather Chat Application

A minimal full-stack application that uses AI to answer weather-related queries. The backend uses FastAPI with LangChain and OpenRouter, while the frontend is a simple React application.

## Features

- Natural language queries about weather (e.g., "What's the weather in Pune?")
- LangChain agent that intelligently decides when to fetch weather data
- Real-time weather information from OpenWeatherMap API
- Clean and minimal React UI

## Tech Stack

- **Frontend**: React
- **Backend**: FastAPI (Python)
- **LLM**: OpenRouter (GPT-3.5-turbo)
- **Framework**: LangChain
- **Weather API**: OpenWeatherMap

## Project Structure

```
SanchAI/
├── backend/
│   ├── main.py          # FastAPI application
│   ├── agent.py         # LangChain agent setup
│   ├── tools.py         # Weather tool implementation
│   ├── requirements.txt # Python dependencies
│   └── .env.example     # Environment variables template
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── App.js       # Main React component
│   │   ├── App.css      # Styles
│   │   ├── index.js     # React entry point
│   │   └── index.css    # Global styles
│   └── package.json     # Node dependencies
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8+ installed
- Node.js 16+ and npm installed
- API keys for:
  - [OpenRouter](https://openrouter.ai/) (for LLM)
  - [OpenWeatherMap](https://openweathermap.org/api) (for weather data)

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file from the example:
   ```bash
   copy .env.example .env  # Windows
   # or
   cp .env.example .env    # macOS/Linux
   ```

6. Edit `.env` and add your API keys:
   ```
   OPENROUTER_API_KEY=your_actual_openrouter_api_key
   OPENWEATHER_API_KEY=your_actual_openweather_api_key
   ```

7. Run the backend server:
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

   The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. (Optional) Create a `.env` file if your backend runs on a different URL:
   ```
   REACT_APP_API_URL=http://localhost:8000
   ```

4. Start the development server:
   ```bash
   npm start
   ```

   The frontend will be available at `http://localhost:3000`

## Usage

1. Make sure both backend and frontend servers are running
2. Open your browser and navigate to `http://localhost:3000`
3. Type a weather query in the input box, for example:
   - "What's the weather in Pune?"
   - "Weather in Mumbai today?"
   - "Tell me about the weather in Delhi"
4. Click "Send" or press Enter
5. The AI agent will process your query and return weather information

## API Endpoints

### POST /chat

Send a natural language query to the AI agent.

**Request:**
```json
{
  "message": "What's the weather in Pune?"
}
```

**Response:**
```json
{
  "response": "Current weather in Pune, IN:\n- Temperature: 28°C (feels like 30°C)\n- Condition: Partly cloudy\n- Humidity: 65%\n- Wind Speed: 3.5 m/s",
  "error": null
}
```

### GET /

Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "message": "Weather Chat API is running"
}
```

## How It Works

1. **User Query**: User types a natural language question in the frontend
2. **Backend Processing**: FastAPI receives the query and passes it to the LangChain agent
3. **Agent Decision**: The LangChain agent (powered by OpenRouter) analyzes the query and determines if weather information is needed
4. **Tool Execution**: If weather is needed, the agent calls the `get_weather` tool which fetches data from OpenWeatherMap
5. **Response Generation**: The agent formats the weather data into a natural language response
6. **Display**: The frontend displays the response to the user

## Environment Variables

### Backend (.env)

- `OPENROUTER_API_KEY`: Your OpenRouter API key
- `OPENWEATHER_API_KEY`: Your OpenWeatherMap API key

### Frontend (.env)

- `REACT_APP_API_URL`: Backend API URL (default: `http://localhost:8000`)

## Troubleshooting

- **Backend won't start**: Check that all dependencies are installed and API keys are set in `.env`
- **Frontend can't connect**: Ensure the backend is running on port 8000, or update `REACT_APP_API_URL`
- **Weather API errors**: Verify your OpenWeatherMap API key is valid and has sufficient credits
- **OpenRouter errors**: Check that your OpenRouter API key is correct and you have credits

## License

This project is provided as-is for educational purposes.

