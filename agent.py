from agno.agent import Agent

from agno.models.openai import OpenAIResponses
from agno.models.groq import Groq

from dotenv import load_dotenv
# from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.websearch import WebSearchTools

load_dotenv()

def build_agent():
    return Agent(
        model = Groq(id='openai/gpt-oss-120b'), # Groq(id='qwen/qwen-3-32b')  / OpenAIResponses(id="gpt-5-mini")
        # tools = [DuckDuckGoTools()],
        tools=[WebSearchTools()],
        markdown=True,
        instructions= "You are a helpful and expert travel agent.",
        add_datetime_to_context = True
    )

agent = build_agent()
# agent.print_response("My budget is 1L INR, should I travel to Goa or Phuket?")
# agent.print_response("What is knowledge cutoff?")
agent.print_response("Is it safe to travel to UAE today?")
# agent.print_response("What is tomorrow's date?")