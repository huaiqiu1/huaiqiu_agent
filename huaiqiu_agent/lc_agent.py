from langchain.tools import Tool
from langchain.agents import initialize_agent
from langchain.chat_models import ChatOpenAI
from tools import search_tickets

llm=ChatOpenAI(model="gpt-4o-mini")

tools=[Tool(name="tickets",func=search_tickets,description="查工单")]

agent=initialize_agent(tools,llm,agent="zero-shot-react-description")

def run(q):
    return agent.run(q)