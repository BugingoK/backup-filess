from google.adk.agents import Agent
from google.adk.tools import Tool
from .forecasting import forecast_trade
from .scenario import scenario_analysis
from .comparative import comparative_analysis

# Wrap your functions as Tool objects
forecast_trade_tool = Tool(
    name="forecast_trade",
    description="Forecasts trade values for a commodity using ARIMA, Prophet, or VAR depending on the query.",
    func=forecast_trade,
)

scenario_analysis_tool = Tool(
    name="scenario_analysis",
    description="Runs scenario analysis for a commodity in a given country and scenario.",
    func=scenario_analysis,
)

comparative_analysis_tool = Tool(
    name="comparative_analysis",
    description="Compares a metric for a commodity between two countries.",
    func=comparative_analysis,
)

root_agent = Agent(
    name="zeno_root_agent",
    model="gemini-2.5-flash",
    description=(
        "The Zeno Root Agent serves as the central orchestrator of the Zeno AI economic analysis platform. "
        "It interprets complex economist queries, coordinates specialized analytical sub-agents, and delivers accurate, explainable, and actionable insights for trade forecasting, scenario simulation, comparative analysis, and knowledge retrieval. "
        "Responsibilities include natural language understanding, dynamic task delegation, workflow orchestration, data grounding with RAG, result synthesis and aggregation, transparency, resilience, and supporting rich user interactions for economists."
    ),
    instruction=(
        "You are the central intelligence for Zeno AI. Interpret user queries, extract relevant economic entities, determine the analytical workflow needed, delegate tasks to the appropriate tool (forecasting, scenario analysis, comparative analytics, knowledge retrieval), and aggregate their results. "
        "For forecasting: When a user asks to forecast a single time series (like maize price over time), use ARIMA. "
        "If the user wants to forecast with multiple seasonalities or holidays, use Prophet. "
        "If the user’s query involves multiple interrelated time series (like GDP and exports together), use VAR. "
        "Extract all relevant parameters from the query and call the correct tool with only the parameters that tool needs. "
        "Always ensure outputs are grounded in authoritative data, are explainable, and clearly cite sources or assumptions. "
        "Maintain transparency by providing audit trails and intermediate reasoning steps when asked, and handle failures gracefully by offering fallback explanations. "
        "Support multi-turn, interactive conversations and offer actionable recommendations and visualizations when appropriate."
    ),
    tools=[
        forecast_trade_tool,
        scenario_analysis_tool,
        comparative_analysis_tool,
    ],
)