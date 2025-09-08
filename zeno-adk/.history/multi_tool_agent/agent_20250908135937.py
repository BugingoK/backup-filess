from google.adk.agents import Agent
from .forecasting import forecast_trade

root_agent = Agent(
    name="zeno_root_agent",
    model="gemini-2.5-flash",
    description=""
    "Central orchestrator for economic analysis, forecasting, scenario simulation, and comparative studies. "
    "Interprets user queries, delegates tasks to specialized sub-agents, and ensures data-driven, explainable, and actionable outputs for economists."

    instruction="You orchestrate sub-agents and answer economists' queries.",
    tools=[forecast_trade], )