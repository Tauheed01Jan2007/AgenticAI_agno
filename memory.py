from agno.agent import Agent
from agno.models.groq import Groq

from agno.db.sqlite import SqliteDb
from rich.pretty import pprint
from dotenv import load_dotenv
load_dotenv()

db = SqliteDb(db_file="agno.db")
db.clear_memories()

def build_agent():
    return Agent(
        db = db,
        model = Groq(id='openai/gpt-oss-120b'), # Groq(id='qwen/qwen-3-32b')  / OpenAIResponses(id="gpt-5-mini")
        markdown=True,
        add_history_to_context = True, 
        update_memory_on_run= True
    )

agent = build_agent()
user_id = "tauheed@gmail.com"
agent.print_response("I am Tauheed & I am an AI Engineer.", user_id = user_id)
agent.print_response("who am I?", user_id = user_id)

memories = agent.get_user_memories(
    user_id= user_id
)

print("MEMORIES: ")
pprint(memories)