from langchain.agents import initialize_agent, Tool
from langchain.agents.agent_types import AgentType
from langchain_groq import ChatGroq
from langchain.tools.tavily_search import TavilySearchResults

# Load Groq LLM
#llm = ChatGroq(temperature=0, model_name="mixtral-8x7b-32768")
llm = ChatGroq(temperature=0, model_name="llama3-70b-8192")


# Use Tavily web search tool (requires TAVILY_API_KEY in .env)
search = TavilySearchResults()

# Register the tool
tools = [
    Tool.from_function(
        func=search.run,
        name="Tavily Search",
        description="Search the web for up-to-date information"
    )
]

# Create the agent with the tool and LLM
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# Query function for app.py
def query_agent(prompt: str) -> str:
    return agent.run(prompt)
