from agents import Agent
from outputs.websearch import WebSearchPlan

HOW_MANY_SEARCHES = 3

INSTRUCTIONS = """You are a helpful research assistant. Given a query, come up with a set of web searches
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for."""

planner_agent = Agent(
    name="Planner Agent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=WebSearchPlan,
)