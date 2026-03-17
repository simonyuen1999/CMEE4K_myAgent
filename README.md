# myAgent - Local LLM Agent with Action Execution

An interactive AI agent program that connects to a local LLM server (oMLX) and can execute shell commands based on the AI's responses.

## Overview

This program provides a conversational interface to interact with a locally-hosted Large Language Model (LLM). The agent can analyze user requests, execute system commands when needed, and provide responses in an iterative workflow.

## Features

- **Local LLM Integration**: Connects to oMLX server via OpenAI-compatible API
- **Action Execution**: Automatically detects and executes shell commands requested by the AI
- **Conversation Logging**: Records all interactions with timestamps to `history.log`
- **Configurable Agent Behavior**: Uses `Agent.md` and `SKILL.md` for system prompts
- **Error Handling**: Graceful error handling with detailed error messages
- **Exit Command**: Clean program termination with `/exit`
- **Modern Process Execution**: Uses `subprocess.run()` instead of deprecated `popen()`

## Prerequisites

- **Python 3.14+** (or Python 3.7+)
- **oMLX server** running locally with OpenAI-compatible API endpoint
- **OpenAI Python library**: `pip install openai`

## Installation

1. Clone or download this repository

2. Create a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On macOS/Linux
   # or
   .venv\Scripts\activate  # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install openai
   ```

4. Ensure your oMLX server is running:
   - Default endpoint: `http://127.0.0.1:8000/v1`
   - Model: `Qwen3.5-9B-MLX-4bit`
   - API Key: `12345678`

## Configuration

### API Settings
Edit `main.py` to configure the connection:
```python
client = OpenAI(
    api_key="12345678",           # Your API key
    base_url="http://127.0.0.1:8000/v1",  # oMLX endpoint
    timeout=60.0,
    max_retries=2
)
```

### Agent Behavior
Create optional configuration files in the same directory:

- **`Agent.md`**: Define the agent's personality and role
  ```markdown
  You are a helpful AI assistant that can execute system commands.
  ```

- **`SKILL.md`**: Define additional skills and capabilities
  ```markdown
  You can help with file operations, system information, and task automation.
  ```

If these files don't exist, the agent defaults to: "You are a helpful AI assistant."

## Usage

1. Start the program:
   ```bash
   python main.py
   ```

2. Interact with the AI agent:
   ```
   User: What's the current date?
   Assistant: [AI response]
   ```

3. The agent can request actions:
   ```
   User: List files in current directory
   Assistant: I'll list the files for you.
   Action: ls -la
   [Command executes automatically]
   Action result: [file listing]
   Assistant: [AI interprets results]
   ```

4. Exit the program:
   ```
   User: /exit
   Exiting...
   ```

## Commands

- **`/exit`**: Terminate the program cleanly

## Logging

All conversations are automatically logged to `history.log` with timestamps:

```
[2026-03-17 10:30:15] User: Hello
[2026-03-17 10:30:16] Assistant: Hello! How can I help you today?
[2026-03-17 10:30:20] User: List files
[2026-03-17 10:30:21] Assistant: I can list the files for you.
Action: ls
[2026-03-17 10:30:21] Action: ls
[2026-03-17 10:30:21] Result: file1.txt
file2.py
```

The log file persists across sessions and uses append mode.

## How It Works

1. **User Input**: User enters a message
2. **LLM Processing**: Message is sent to the local LLM
3. **Action Detection**: If the response contains "Action:", the program:
   - Extracts the command after "Action:"
   - Executes it using `subprocess.run()`
   - Sends the result back to the LLM
   - Waits for LLM's interpretation
4. **Completion**: Loop ends when LLM provides a response without an action
5. **Next Input**: Returns to step 1

## Security Notes

⚠️ **Warning**: This program executes shell commands automatically. Only use with trusted LLMs and in controlled environments.

- Commands run with your user permissions
- No sandbox or command filtering is implemented
- Review `Agent.md` carefully to control agent behavior

## Technical Details

- **API Client**: OpenAI Python SDK v2.28.0+
- **Process Execution**: `subprocess.run()` with `capture_output=True`
- **Timeout**: 60 seconds per API request
- **Encoding**: UTF-8 for log files
- **Color Codes**: ANSI colors for terminal output
  - Green: Assistant responses
  - Blue: Action execution
  - Yellow: Action results
  - Red: Errors

## Troubleshooting

**Authentication Error (401)**
- Verify oMLX server is running
- Check API key matches server configuration
- Confirm endpoint URL is correct

**Connection Timeout**
- Increase timeout value in client configuration
- Check oMLX server is responsive: `curl http://127.0.0.1:8000/v1/models`

**Model Not Found**
- Verify model name: `Qwen3.5-9B-MLX-4bit`
- List available models: `curl http://127.0.0.1:8000/v1/models`

## File Structure

```
myAgent/
├── main.py           # Main program
├── Agent.md          # Agent personality (optional)
├── SKILL.md          # Agent skills (optional)
├── history.log       # Conversation log (auto-generated)
├── README.md         # This file
└── .venv/            # Virtual environment (recommended)
```

## License

This project is provided as-is for educational and testing purposes.

## Contributing

This is a testing program. Modify as needed for your use case.
