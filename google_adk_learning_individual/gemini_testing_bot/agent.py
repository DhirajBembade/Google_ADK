"""Google ADK agent powered by Gemini."""

from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent

load_dotenv(Path(__file__).with_name(".env"), override=True)

root_agent = Agent(
    model="gemini-3.5-flash",
    name="gemini_agent",
    description="A helpful assistant powered by Gemini.",
    instruction="Answer the user's questions clearly and accurately.",
)
