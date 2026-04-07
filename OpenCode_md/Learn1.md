# OpenCode Plan Mode - Tools vs Permissions

## Question
If I create the custom plan agent to edit: true, will OpenCode still request my permission to edit? Or, OpenCode direct edit the file in Plan mode without asking?

## Answer
Good question! There's a distinction between **tools** and **permissions** in OpenCode:

- **`tools`**: Controls which tools the agent *can* access
- **`permission`**: Controls whether the agent needs approval to use those tools

So even if you set `edit: true` in tools, you can still require approval with permission:

```json
{
  "agent": {
    "my-plan": {
      "tools": {
        "edit": true
      },
      "permission": {
        "edit": "ask"  // Will ask for approval
      }
    }
  }
}
```

### Permission options

| Value   | Behavior                                              |
|---------|-------------------------------------------------------|
| `"ask"` | Prompt for approval before running (default for plan) |
| `"allow"` | Allow all operations without approval              |
| `"deny"` | Disable the tool entirely                          |

### To answer your question

If you set both `"tools": { "edit": true }` and `"permission": { "edit": "allow" }`, then yes - OpenCode will **direct edit without asking**.

If you use `"permission": { "edit": "ask" }`, it will still prompt for your approval even in plan mode.

## Default Plan Mode Behavior

By default, the built-in **Plan mode** has **all edit tools disabled**:

- `write: false` - Cannot create new files
- `edit: false` - Cannot modify existing files
- `bash: false` - Cannot execute shell commands

This makes Plan mode **read-only** by default, designed for analysis and planning without making changes.

## How to Customize Plan Mode

### Option 1: Configure in opencode.json

Edit/create `opencode.json` in your project or global config (`~/.config/opencode/opencode.json`):

```json
{
  "agent": {
    "plan": {
      "description": "Custom plan mode with some editing capabilities",
      "tools": {
        "write": true,
        "edit": true,
        "bash": false
      },
      "permission": {
        "edit": "ask",
        "write": "ask"
      }
    }
  }
}
```

### Option 2: Create a custom agent (recommended)

Create a markdown file at one of these locations:

| Location | Scope |
|----------|-------|
| `.opencode/agents/my-plan.md` | Project-specific |
| `~/.config/opencode/agents/my-plan.md` | Global (all projects) |

Example `.opencode/agents/my-plan.md`:

```markdown
---
description: Custom plan mode with editing capabilities
mode: primary
tools:
  write: true
  edit: true
  bash: false
permission:
  edit: "ask"
  write: "ask"
---
You are in custom plan mode. Analyze code and suggest improvements.
Ask for permission before making any changes.
```

### Option 3: Use the interactive command

Run:
```bash
opencode agent create
```

This will guide you through creating a new agent interactively.

## Where to Put the Configuration

1. **Project-specific**: Create `.opencode/agents/` directory in your project
2. **Global (user-wide)**: Use `~/.config/opencode/agents/`

The configuration file must have `.md` extension and include YAML frontmatter with the agent settings.
