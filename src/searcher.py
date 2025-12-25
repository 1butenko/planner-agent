import asyncio
from agents import Runner
from ai_agents.planner_agent import planner_agent
from ai_agents.search_agent import search_agent
from outputs.websearch import WebSearchPlan, WebSearchItem

async def plan_searches(query : str):
    print("Planing searches...")
    result = await Runner.run(planner_agent, f"Query: {query}")
    print(f"Will perform {len(result.final_output.searches)} searches")
    return result.final_output

async def perform_searches(search_plan : WebSearchPlan):
    print("Searching....")
    tasks = [asyncio.create_task(search(item)) for item in search_plan.searches]
    results = await asyncio.gather(*tasks)
    print("Finished searching!")
    return results

async def search(item : WebSearchItem):
    input = f"Search term: {item.query}\nReason for searching: {item.reason}"
    result = await Runner.run(search_agent, input)
    return result.final_output