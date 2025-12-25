import asyncio
from dotenv import load_dotenv
from agents import trace
from searcher import plan_searches, perform_searches
from emailer import write_report, send_email

load_dotenv(override=True)

query ="Latest AI Agent frameworks in 2025"

async def main():
    with trace("Research trace"):
        print("Starting research...")
        search_plan = await plan_searches(query)
        search_results = await perform_searches(search_plan)
        report = await write_report(query, search_results)
        await send_email(report)  
        print("Email has been sent!")

asyncio.run(main())