from agents import Runner
from outputs.report import ReportData
from ai_agents.writer_agent import writer_agent
from ai_agents.email_agent import email_agent

async def write_report(query : str, search_results : list[str]):
    print("Creating report...")
    input = f"Original query: {query}\nSummarized search results: {search_results}"
    result = await Runner.run(writer_agent, input)
    print("Finished writing report")
    return result.final_output

async def send_email(report : ReportData):
    print("Writing email...")
    result = await Runner.run(email_agent, report.markdown_report)
    print("Email sent")
    return report