from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.wikipedia import WikipediaTools
import streamlit as st

from dotenv import load_dotenv

load_dotenv()
st.title(":red[AI Agent]")

ques = st.text_input("Enter a Questions: ",)
api_keys = st.secrets["GOOGLE_API_KEY"]
def ai_agent():
    return Agent(
        model=Gemini(id="gemini-3.5-flash-lite", api_key=api_keys),
        tools=[WikipediaTools()],
        instructions= "You are a helpful and question and answer agent in details.",
        add_datetime_to_context=True
    )
    
agent = ai_agent()
button = st.button("Submit")
if button:
    with st.spinner("Working..."):
        response = agent.run(
            f"{ques}"
        )
    st.markdown("Questions and Answer")
    st.markdown(response.content)
