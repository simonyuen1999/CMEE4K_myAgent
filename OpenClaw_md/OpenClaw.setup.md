# OpenClaw Setup Guide

## Prerequisites

### Moonshot API Key

Login to [Moonshot Platform](https://platform.moonshot.cn/console/api-keys) and generate the API key:

```
sk-XEYqBau31QEruyglyF5j3qWcvjIGE__________yH3zg44fz
```

## Initial Setup

### Launch OpenClaw with Ollama

Use this command to launch OpenClaw with the Kimi cloud model:

```bash
ollama launch openclaw --model kimi-k2.5:cloud
```

### Ollama Authentication

Even though Ollama process is running on this machine and the models are downloaded, you still need to login to Ollama with your Google email before Ollama can use cloud models.

#### Check Available Models

```bash
ollama list
```

Output:
```
NAME               ID              SIZE      MODIFIED    
kimi-k2.5:cloud    6d1c3246c608    -         4 hours ago    
qwen3-vl:latest    901cae732162    6.1 GB    2 weeks ago 
```

## Configuration

### Add Moonshot API Key to OpenClaw Config

Edit `.openclaw/openclaw.json` file and add the Moonshot API key:

```json
{
  "models": {
    "providers": {
      "ollama": {
        "baseUrl": "http://127.0.0.1:11434/v1",
        "apiKey": "sk-XEYqBau31QEruyglyF5j3qWcvjIGE__________yH3zg44fz",
        "api": "openai-completions"
      }
    }
  }
}
```

### Verify Model Status

Check your OpenClaw model configuration:

```bash
openclaw models status
```

Output:
```
🦞 OpenClaw 2026.2.22-2 (45febec) — Your config is valid, your assumptions are not.

Config        : ~/.openclaw/openclaw.json
Agent dir     : ~/.openclaw/agents/main/agent
Default       : ollama/kimi-k2.5:cloud
Fallbacks (0) : -
Image model   : -
Image fallbacks (0): -
Aliases (0)   : -
Configured models (0): all

Auth overview
Auth store    : ~/.openclaw/agents/main/agent/auth-profiles.json
Shell env     : off
Providers w/ OAuth/tokens (0): -
- ollama effective=models.json:sk-XEYqB...H3zg44fz | models.json=sk-XEYqB...H3zg44fz | source=models.json: ~/.openclaw/agents/main/agent/models.json

OAuth/token status
- none
```

## Advanced Configuration

### Setting Heartbeat Interval

Ask OpenClaw to add/change its heartbeat to 30 minutes. It will update the `openclaw.json` file and add:

```json
{
  "agents": {
    "defaults": {
      "model": {
        "primary": "ollama/kimi-k2.5:cloud"
      },
      "workspace": "/home/simon/.openclaw/workspace",
      "compaction": {
        "mode": "safeguard"
      },
      "heartbeat": {
        "every": "30m",
        "target": "last"
      }
    }
  }
}
```

## Device Pairing

The pairing system lets you approve new numbers on-the-fly without editing config files.

### Approve a Pairing Code

To approve a specific pairing code (e.g., 5LRWPS2H):

```bash
openclaw pairing approve 5LRWPS2H
```

### Approve by Phone Number

```bash
openclaw pairing approve +<phone_number>
```

### Auto-approve All Pending Requests

```bash
openclaw pairing approve --all
```

Once approved, that number can message you immediately (persists until removed).

## Token Management

Token management is important for understanding context window usage.

### What Gets Passed to the LLM on Each Turn

1. **System prompt** (~10-25k tokens) - static: SOUL.md, AGENTS.md, TOOLS.md, skills, my instructions, etc.
2. **Conversation history** - prior messages in this session (varies)
3. **Your current message** - just the new input

### Context Window

**Context window:** 131,072 tokens for this model (kimi-k2.5:cloud). That's pretty large.

### Message Compaction

Does it grow to infinity? No — OpenClaw has compaction enabled (you set it to "safeguard" mode). When the session gets long:

- Older messages get summarized/consolidated
- Keeps recent detailed context, older stuff becomes summary
- Prevents infinite growth

### When to Start a New Session

Do you need a new session to reset tokens?

Not usually — compaction handles it. But starting fresh helps if:

- The conversation has wandered into unrelated topics
- You want to clear accumulated context entirely
- Token usage feels high (check with `/status`)

### Session Management Commands

To start fresh:

```bash
openclaw sessions list          # see your sessions
openclaw sessions compact main  # force summarize current
# or just stop and start a new conversation
```

## Session Management

### Commands to List/Resume Sessions

| Command | What it does |
|---------|-------------|
| `openclaw sessions list` | List all your sessions |
| `openclaw sessions list --json` | Full details (session keys) |
| `openclaw sessions history agent:main:main` | See this session's message history |
| `openclaw sessions resume <session-key>` | Go back to a specific session |

### Starting a New Conversation

- Just start typing — if you use a different interface (WhatsApp vs webchat vs CLI), it may create separate sessions
- Or use `openclaw chat --new` to force a fresh session

### Switching Between Sessions

```bash
# List sessions to get the key
openclaw sessions list

# Resume a specific one
openclaw sessions resume agent:main:main
```

Each session keeps its own history. WhatsApp messages, webchat, and CLI can all go to different sessions depending on how you're connected.

## GUI vs CLI Session Management

### Reality Check

The TUI and WebChat interfaces you're using (`openclaw-control-ui`) are typically **single-session** — they don't have a built-in session browser like the CLI does. They're designed for "current chat" mode.

### To Access Multiple Sessions from GUI

1. **Use the CLI** — run `openclaw sessions list` to see all, then `openclaw sessions resume <key>` to switch

2. **Or use different entry points** — each channel (WhatsApp, webchat, CLI) can maintain its own session:
   - WhatsApp messages → one session
   - Web UI → another session  
   - CLI chat → another session

3. **Start fresh in GUI:**
   ```bash
   openclaw chat --new
   ```

### Bottom Line

If you want to manage/switch between multiple ongoing conversations, the **CLI** is the tool for that (`openclaw sessions` commands). The GUI interfaces are more "one conversation at a time."
