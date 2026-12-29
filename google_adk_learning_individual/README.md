# Google ADK agents

This folder contains three independent ADK agents. Each agent has its own `agent.py` and `.env` file:

| Agent folder | Provider | Model configuration |
| --- | --- | --- |
| `gemini_testing_bot` | Google Gemini | `gemini-3.5-flash` in `agent.py` |
| `azure_testing_bot` | Azure OpenAI | Deployment settings in its `.env` |
| `openai_testing_bot` | OpenAI API | `OPENAI_MODEL` in its `.env` (defaults to `gpt-6-luna`) |

## Set up the environment

From the repository root, where `pyproject.toml` is located:

```bash
uv python install
uv venv
uv sync
```

To activate the environment manually:

**macOS/Linux:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```bat
.venv\Scripts\activate.bat
```

Or use `uv run` in the commands below without activating the environment.

## Configure credentials

Add your Google AI Studio key to `gemini_testing_bot/.env`:

```dotenv
GOOGLE_API_KEY=your_google_api_key
```

Add your Azure OpenAI settings to `azure_testing_bot/.env`:

```dotenv
AZURE_OPENAI_API_KEY=your_azure_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-12-01-preview
AZURE_OPENAI_DEPLOYMENT=your_deployment_name
```

Get the Azure key and endpoint from the same Azure OpenAI resource. The deployment value must match the deployment name shown in Azure.

Add your OpenAI key to `openai_testing_bot/.env`:

```dotenv
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-6-luna
```

Keep all `.env` files private. The parent `.gitignore` excludes them from Git.

## Run an agent

Run these commands from this folder (`google_adk_learning_individual`):

```bash
uv run adk run gemini_testing_bot
uv run adk run azure_testing_bot
uv run adk run openai_testing_bot
```

Each command opens an interactive chat with that provider. Use `Ctrl+C` to stop it.

To use the browser interface with all three agents:

```bash
uv run adk web .
```

Open the local URL printed in the terminal and choose an agent.

## Test the bots

ADK test files use the `.test.json` suffix. Each file describes a test conversation and expected behavior. Put test files inside the relevant agent folder, for example:

```text
gemini_testing_bot/
  tests/
    basic_chat.test.json
azure_testing_bot/
  tests/
    basic_chat.test.json
openai_testing_bot/
  tests/
    basic_chat.test.json
```

You can create and save evaluation cases in the ADK web UI: start `uv run adk web .`, select an agent, chat with it, then use the Eval tab to save the conversation. For `adk test`, put a valid `.test.json` file in that agent's `tests/` folder. Tests call the configured model, so the matching API key and provider configuration must be valid.

Run tests for an individual agent from this folder (`google_adk_learning_individual`):

```bash
uv run adk test gemini_testing_bot
uv run adk test azure_testing_bot
uv run adk test openai_testing_bot
```

`adk test` searches the selected folder for agent test JSON files. If a folder has no `.test.json` files, there are no test cases to run. `uv run adk test --help` shows the available options, including `--rebuild`.

## Useful CLI commands

```bash
uv run adk
uv run adk run --help
uv run adk test --help
uv run adk eval --help
```

For ADK's test-file format and evaluation workflow, see the [ADK evaluation guide](https://adk.dev/evaluate/index).
