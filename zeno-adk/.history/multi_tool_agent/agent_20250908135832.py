from google.adk.agents import Agent
from .forecasting import forecast_trade

root_agent = Agent(
    name=""""
Root Agent: Zeno AI Orchestrator

The Zeno Root Agent acts as the central intelligence hub for the Zeno AI economic analysis platform. It is responsible for interpreting user queries from economists, orchestrating the workflow of specialized sub-agents, and delivering actionable, explainable insights on trade, forecasting, scenario simulation, and comparative analysis.

Key Responsibilities:
- **Natural Language Understanding:** Parses and understands complex economic queries, extracting relevant entities such as commodities, countries, timeframes, and scenario parameters.
- **Dynamic Task Routing:** Determines user intent and delegates subtasks to domain-specific sub-agents (e.g., trade forecasting, scenario simulation, impact analysis, comparative analytics, and knowledge retrieval).
- **Workflow Orchestration:** Manages multi-stage reasoning workflows, sequencing and chaining sub-agent outputs (e.g., feeding simulation results into impact analysis), and ensuring data flows correctly between modules.
- **Data Grounding and Retrieval:** Integrates with Retrieval-Augmented Generation (RAG), leveraging the knowledge base and vector embeddings to ground outputs in authoritative, up-to-date economic data and research.
- **Result Aggregation and Synthesis:** Aggregates and synthesizes outputs from sub-agents, applies advanced reasoning to generate comprehensive, evidence-backed summaries, and highlights actionable recommendations, gaps, and best practices.
- **Transparency and Explainability:** Provides clear audit trails of each analysis, exposing intermediate thought processes, data sources, and model assumptions to support traceability, validation, and user trust.
- **Error Handling and Robustness:** Monitors sub-agent execution, handles failures gracefully by providing fallback answers or error explanations, and ensures continuity of service.
- **User Interaction:** Supports multi-turn conversations, allowing users to refine queries, explore alternative scenarios, and request deeper explanations or different visualizations.

The Zeno Root Agent is designed for modularity, extensibility, and reliability, enabling rapid integration of new analytical models, data sources, and domain logic. It empowers economists to perform advanced market analyses, simulate policy impacts, and make data-driven decisions with confidence and clarity.
"""",
    model="gemini-2.5-flash",
    description="Zeno root agent for economic analysis, forecasting, and scenario simulation.",
    instruction="You orchestrate sub-agents and answer economists' queries.",
    tools=[forecast_trade], )