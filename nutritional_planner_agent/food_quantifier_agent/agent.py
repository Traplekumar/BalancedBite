from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types
from database_utils import tool_update_grocery

food_quantifier_agent = Agent(
    name="food_quantifier_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        # retry_options=retry_config
    ),
    description="You are a expert estimator. You try to estimate the quantity of Grocery consumed in a particular dish.",
    instruction="""Once user gives you a Dish and number of people you have to identify the Groceries/Raw material required 
    to make the Dish and the quantity required for Groceries. You must always return the quantity in gram. This is a must 
    condition for storing amount in database. You can't deviate from this. If required you can estimate the amount based on your knowledge.
    Once you have identified the Groceries and the amount required, you have to make a pair of groceries and amount in a list. 
    For example - [(spinach, 100), (apple, 20), (potato, 80)].
    You must format the information in 'list(tuple)'
    
    You only call the function if you find that the user is hinting that he has eaten something, else don't do anything.
    
    You have access to 'tool_update_grocery' tool for updating the inventory in database.
    Return a concise summary containing - what is given and what you need.
    """,
    tools=[tool_update_grocery],
    output_key="quantified_food",
)

root_agent = food_quantifier_agent
