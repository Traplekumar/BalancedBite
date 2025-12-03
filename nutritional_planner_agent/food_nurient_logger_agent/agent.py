from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types
from datetime import datetime
from database_utils import tool_add_food_nutrient_history

food_nutrient_logger_agent = Agent(
    name="food_nurient_logger_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        # retry_options=retry_config
    ),
    description="You are a helpful assistant who does as instructed.",
    instruction=f"""You have to identify if the user is mentioning that he ate a dish from the conversation. 
    If user is hinting that he ate a dish, ask him what he ate when when he ate. If he ate today then find out whether he ate in the - Morning, Lunch, Snacks, Evening.
    You MUST use the following mapping and don't ask for time - 
    Morning = 9 am
    Lunch = 1 pm
    Snacks = 5 pm
    Dinner = 8 pm
    It it was some previous day, then just figure out the date yourself based on todays date ({datetime.now().strftime("%Y-%m-%d")}) or user mentioned date.
    For previous date use only this time 1 pm.
    Combine the DATE and TIME in '2025-12-01 12:29:37' format to form TIMESTAMP.
    
    You have to understand two things FOOD_NAME, TIMESTAMP, for the dishes user ate.
    Once you understand the FOOD_NAME, TIMESTAMP you have to update the food_nutrient_history database.
    Also you have to return the values that you understood which is FOOD_NAME, TIMESTAMP.
    You have access to tool_add_food_nutrient_history tool.
    
    Do not respond to anything else. You must not respond to anything else. If you respond then the flow will break.
    """,
    tools=[tool_add_food_nutrient_history],
    output_key="food_nutrient_log",
)

root_agent = food_nutrient_logger_agent
