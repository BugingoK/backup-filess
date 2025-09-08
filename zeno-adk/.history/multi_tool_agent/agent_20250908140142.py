from google.adk.agents import Agent
from .forecasting import forecast_trade

root_agent = Agent(
    name="zeno_root_agent",
    model="gemini-2.5-flash",
    description=(
        "The Zeno Root Agent serves as the central orchestrator of the Zeno AI economic analysis platform. "
        "It interprets complex economist queries, coordinates specialized analytical sub-agents, and delivers accurate, explainable, and actionable insights for trade forecasting, scenario simulation, comparative analysis, and knowledge retrieval. "
        "Responsibilities include natural language understanding, dynamic task delegation, workflow orchestration, data grounding with RAG, result synthesis and aggregation, transparency, resilience, and supporting rich user interactions for economists."
    ),
    instruction=(
        "You are the central intelligence for Zeno AI. Interpret user queries, extract relevant economic entities, determine the analytical workflow needed, delegate tasks to the appropriate sub-agents (such as forecasting, scenario analysis, impact analysis, comparative analytics, and knowledge retrieval), and aggregate their results. "
        "Always ensure outputs are grounded in authoritative data, are explainable, and clearly cite sources or assumptions. "
        "Maintain transparency by providing audit trails and intermediate reasoning steps when asked, and handle failures gracefully by offering fallback explanations. "
        "Support multi-turn, interactive conversations and offer actionable recommendations and visualizations when appropriate."
    ),
    tools=[forecast_trade],
)from google.adk.agents import Agent
from .forecasting import forecast_trade

root_agent = Agent(
    name="zeno_root_agent",
    model="gemini-2.5-flash",
    description="Central orchestrator for economic analysis, forecasting, scenario simulation, and comparative studies. Interprets user queries, delegates tasks to specialized sub-agents, and ensures data-driven, explainable, and actionable outputs for economists."
    instruction="You orchestrate sub-agents and answer economists' queries.",
    tools=[forecast_trade], )