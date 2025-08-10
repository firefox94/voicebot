import logging
from livekit.agents import function_tool, RunContext
import requests
from langchain_community.tools import DuckDuckGoSearchRun

@function_tool
async def weather(context: RunContext, city: str) -> str:
    """Get the weather for a given city"""
    try:
        response = requests.get(f"http://wttr.in/{city}?format=3")
        if response.status_code == 200:
            logging.info(f"Weather data for {city}: {response.text.strip()}")
            return response.text.strip()
        else:
            logging.error(f"Failed to get weather data for {city}: {response.status_code}")
            return f"Sorry I cound not found the information"
    except Exception as e:
        logging.error(f"Error fetching weather data: {e}")
        return "Sorry, I couldn't retrieve the weather information at this time."                        

@function_tool
async def search(query: str, run_context: RunContext) -> str:
    """
    Search the web using DuckDuckGo.
    """
    try:
        results = DuckDuckGoSearchRun().run(tool_input=query)
        logging.info(f"Search results for '{query}': {results}")
        return f"Here is what I found: {results}"
    except Exception as e:
        logging.error(f"Error during search: {e}")
        return "Sorry, I couldn't find any information on that."