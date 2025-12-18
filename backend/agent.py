"""
LangChain agent setup with OpenRouter LLM and weather tool.
"""
import os
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools import get_weather


def create_agent():
    """
    Create and configure a LangChain agent with OpenRouter LLM and weather tool.
    
    Returns:
        AgentExecutor instance ready to use
    """
    # Get OpenRouter API key from environment
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY environment variable is not set")
    
    # Configure OpenRouter LLM
    # Using OpenAI-compatible interface with OpenRouter endpoint
    llm = ChatOpenAI(
        model="openai/gpt-3.5-turbo",  # You can change this to any model on OpenRouter
        openai_api_key=api_key,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.7,
    )
    
    # Define the tools available to the agent
    tools = [get_weather]
    
    # Create a prompt template for the agent
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful AI assistant that can answer questions and provide weather information.
        
When a user asks about weather, use the get_weather tool to fetch current weather data for the specified city.
Always provide clear, friendly, and informative responses.

If the user asks about weather, you MUST use the get_weather tool to get the latest information.
If the query is not about weather, answer directly without using tools."""),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    # Create the agent
    agent = create_openai_tools_agent(llm, tools, prompt)
    
    # Create agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,  # Set to False in production for less logging
        handle_parsing_errors=True
    )
    
    return agent_executor

