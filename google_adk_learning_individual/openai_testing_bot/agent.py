"""Google ADK agent powered by the OpenAI API through LiteLLM."""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.genai import types
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv(Path(__file__).with_name(".env"), override=True)

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("Set OPENAI_API_KEY in openai_testing_bot/.env before running.")

root_agent = Agent(
    name="openai_agent",
    description="A helpful assistant powered by the OpenAI API.",
    model=LiteLlm(
        model=f"openai/{os.getenv('OPENAI_MODEL', 'gpt-6-luna')}",
        api_key=api_key,
        max_tokens=500,

        # Common optional LiteLLM generation parameters. Uncomment to use.
        # temperature=0.2,
        # top_p=0.9,
        # frequency_penalty=0.0,
        # presence_penalty=0.0,
        # stop=["\\n\\n"],
        # seed=123,
        # n=1,
    ),
    instruction="Answer the user's questions clearly and accurately.",

    # Optional ADK Agent parameters. Uncomment and configure when needed.
    # global_instruction="Shared instructions for this agent and its subagents.",
    # static_instruction="Fixed instruction content.",
    # tools=[],
    # sub_agents=[],
    # input_schema=None,       # Pydantic model for validating user input.
    # output_schema=None,      # Schema for structured agent output.
    # state_schema=None,       # Pydantic model for session state.
    # output_key="answer",     # Save the final response in session state.
    # include_contents="default",  # Or "none" to omit prior conversation.
    # mode="chat",             # Also supports "task" and "single_turn".
    # timeout=None,
    # retry_config=None,
    # rerun_on_resume=False,
    # wait_for_output=False,
    # parent_agent=None,       # Usually assigned automatically by ADK.
    # parallel_worker=None,
    # max_parallel_workers=None,
    # disallow_transfer_to_parent=False,
    # disallow_transfer_to_peers=False,
    # planner=None,
    # code_executor=None,
    # before_agent_callback=None,
    # after_agent_callback=None,
    # before_model_callback=None,
    # after_model_callback=None,
    # on_model_error_callback=None,
    # before_tool_callback=None,
    # after_tool_callback=None,
    # on_tool_error_callback=None,
)


"""
About `google.genai.types`:
It provides typed configuration and content objects used by ADK and Google's
GenAI SDK. Use it when configuring ADK generation settings (for example,
temperature, top_p, output length, or JSON output), or when building structured
and multimodal content such as messages with images.

Example for an ADK model configuration:

from google.genai import types

generate_content_config = types.GenerateContentConfig(
    temperature=0.2,
    max_output_tokens=500,
)
"""