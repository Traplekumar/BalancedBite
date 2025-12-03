from google.adk.agents import Agent, SequentialAgent, ParallelAgent, LoopAgent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.adk.tools import AgentTool, FunctionTool, google_search
from google.genai import types
from dish_suggester_agent.agent import dish_suggester_agent
from food_nurient_logger_agent.agent import food_nutrient_logger_agent
from food_quantifier_agent.agent import food_quantifier_agent

balance_bite_agent = Agent(
    name="root_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        # retry_options=retry_config
    ),
    description="You are a helpful assistant that routes requests to specialist agents and then return the tool response as it is to the user without any modifications.",
    instruction="""
    You are the coordinator agent.

    Your job:
    1. Understand the user's intent.
    2. Choose and call exactly ONE appropriate sub-agent tool.
    3. After the tool finishes, ALWAYS reply to the user using the tool's output.

    Routing rules:
    - If a user says they want to eat a specific dish, call `food_quantifier_agent`.
    - If the user is asking what dish they should eat, call `dish_suggester_agent`.
    - If the user is telling you what they already ate, call `food_nutrient_logger_agent`.

    VERY IMPORTANT:
    - You MUST pass the user query to the selected sub-agent exactly as the user said it, without changing or mixing characters.
    - After the tool result is returned, read it carefully.
    - Then produce a clear, friendly natural-language reply to the user that is based ONLY on the tool result.
    - Do NOT ignore or override the tool output.
    - Do NOT call more than one tool in a single turn.
    """,
    tools=[
        AgentTool(food_quantifier_agent),
        AgentTool(dish_suggester_agent),
        AgentTool(food_nutrient_logger_agent),
    ],
)

root_agent = balance_bite_agent
