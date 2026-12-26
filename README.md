# Colab-mcp

An MCP server for bridging your local agent to a Colab session in the browser.

This repository is a fork of [googlecolab/colab-mcp](https://github.com/googlecolab/colab-mcp) with a small compatibility fix for Cursor and similar IDEs.

# Cursor and similar IDEs

The official server advertises notebook tools only after the Colab browser tab connects, then sends `notifications/tools/list_changed`. Cursor, Grok Build, and some other IDEs snapshot the tool list at startup and never refresh it, so tools such as `get_cells` and `add_code_cell` stay invisible.

This fork pre-registers the current Colab notebook tools on the disconnected stub:

- `get_cells`
- `add_code_cell` (`cellIndex`, `language`, `code`)
- `add_text_cell` (`cellIndex`, `content`)
- `update_cell`
- `run_code_cell`
- `delete_cell`
- `move_cell`

Call `open_colab_browser_connection` first. Until the browser tab connects, those tools return a short not-connected message. After the connection succeeds, the same tool names are forwarded to the live Colab frontend.

# Supported Clients
The client must run locally on your device.

Clients that support `notifications/tools/list_changed` can use either the official server or this fork:
- Gemini CLI
- Claude Code
- Windsurf

Clients that snapshot tools at startup should use this fork:
- Cursor
- Grok Build
- other IDEs with the same tool-list behavior


# Setup

- Install `uv` (`pip install uv`)
- Configure for usage (eg for mcp.json style services):

```
...
  "mcpServers": {
    "colab-mcp": {
      "command": "uvx",
      "args": ["git+https://github.com/vinte97/colab-mcp"],
      "timeout": 30000
    }
  }
...
```

(If you have a non-standard default package index (**Googlers**), you may also need to add `--index https://pypi.org/simple`)

# Issues & Discussions

We are using GitHub [discussions](https://github.com/googlecolab/colab-mcp/discussions) as the
place for issue discussion and feature requests. As discussions mature into action items, we
will add those items as issues. This helps us ensure that issues in the issue tracker are
well-understood, deduplicated, and actionable. For these reasons, **please do <u>NOT</u> open
issues directly.** 

# Contributing 
We unfortunately don't have the bandwidth to support review of external contributions, and we 
don't want user PRs to languish, so we aren't accepting any external contributions right now.

If you have a great idea or pain point, we would love to hear about it on our 
[discussions](https://github.com/googlecolab/colab-mcp/discussions) page - the preferred place 
for issue discussion and feature requests.

# Internal - For Colab Developers

### Prerequisites

- `uv` is required (`pip install uv`)
- Configure git hooks to run repo presubmits

```shell
git config core.hooksPath .githooks
```

### Gemini CLI setup

```
...
  "mcpServers": {
    "colab-mcp": {
      "command": "uv",
      "args": ["run", "colab-mcp"],
      "cwd": "/path/to/github/colab-mcp",
      "timeout": 30000
    }
  }
...
```
