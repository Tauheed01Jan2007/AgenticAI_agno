import streamlit as st    
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title="YouTube Video Analyzer",
    layout="centered"
)

# cache - fast access, temp storage => most freq accessed
st.title("🎥 AI YouTube Video Analyzer")

def get_agent():
    return build_youtube_agent()

agent = get_agent()

# input box
video_url = st.text_input("Enter Youtube Video Link")
button = st.button("Analyze Video")

if video_url and button:
    with st.spinner("Analyzing video...."):
        response = agent.run(
             f"Analyze this video: {video_url}"
        )       
    st.markdown("Analysis Report of Video: ")   
    st.markdown(response.content)