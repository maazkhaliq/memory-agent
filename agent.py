from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

llm=ChatGoogleGenerativeAI(
    api_key="AIzaSyBKuBTjlH90ZHRA1zMuvzwc_SB9-PG0aa8",
    model="gemini-2.5-flash",
    temperature=0,
    max_tokens=None,
    Timeout=None,
    max_retries=2
)

def get_weather(city : str)->str:
    """Get weather for a given city"""
    return f"Its always sunny in{city}."

memory=InMemorySaver()

memory_agent=create_react_agent(
    model=llm,
    tools=[get_weather],
    prompt="You are a helpful assistant.",
    checkpointer=memory
)
