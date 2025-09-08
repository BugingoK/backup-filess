from google.adk.agents import Agent

root_agent = Agent(
    name="zeno_root_agent",
    model="gemini-2.0-flash",
    description="Zeno root agent for economic analysis, forecasting, and scenario simulation.",
    instruction="You orchestrate sub-agents and answer economists' queries.",
    tools=[forecast_trade],  # Add other tools as you implement them
)