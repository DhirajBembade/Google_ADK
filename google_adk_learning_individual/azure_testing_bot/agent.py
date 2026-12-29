"""Google ADK agent that uses an Azure OpenAI chat deployment through LiteLLM.

Configure the AZURE_OPENAI_* values in this folder's .env file.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv(Path(__file__).with_name(".env"), override=True)

required_settings = (
    "AZURE_OPENAI_API_KEY",
    "AZURE_OPENAI_ENDPOINT",
    "AZURE_OPENAI_API_VERSION",
    "AZURE_OPENAI_DEPLOYMENT",
)
missing_settings = [name for name in required_settings if not os.getenv(name)]
if missing_settings:
    raise ValueError(
        "Missing Azure OpenAI settings in azure_testing_bot/.env: "
        + ", ".join(missing_settings)
    )

root_agent = Agent(
    model=LiteLlm(
        model=f"azure/{os.environ['AZURE_OPENAI_DEPLOYMENT']}",
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_base=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_version=os.environ["AZURE_OPENAI_API_VERSION"],
    ),
    name="azure_openai_agent",
    description="A helpful assistant powered by an Azure OpenAI deployment.",
    instruction="Answer the user's questions clearly and accurately.",
)
