"""
FastAPI backend for the weather chat application.
Provides a POST /chat endpoint that processes natural language queries.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import create_agent
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="Weather Chat API", version="1.0.0")

# Configure CORS to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],  # React default ports "http://localhost:3000", "http://localhost:5173"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the agent (created once at startup)
agent_executor = None


@app.on_event("startup")
async def startup_event():
    """Initialize the LangChain agent when the app starts."""
    global agent_executor
    try:
        agent_executor = create_agent()
        print("Agent initialized successfully")
    except Exception as e:
        print(f"Error initializing agent: {e}")
        raise


# Request/Response models
class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    error: str | None = None


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "Weather Chat API is running"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process a natural language query and return a response.
    
    The agent will determine if the query needs weather information
    and call the weather tool if necessary.
    """
    if not agent_executor:
        raise HTTPException(
            status_code=500,
            detail="Agent not initialized. Please check server logs."
        )
    
    if not request.message or not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )
    
    try:
        # Invoke the agent with the user's message
        result = agent_executor.invoke({"input": request.message})
        
        # Extract the response from the agent result
        response_text = result.get("output", "Sorry, I couldn't process your request.")
        
        return ChatResponse(response=response_text)
        
    except Exception as e:
        error_message = f"Error processing request: {str(e)}"
        print(error_message)
        return ChatResponse(
            response="",
            error=error_message
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

