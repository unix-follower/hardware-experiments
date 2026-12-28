# Hardware MCP server

## Format/Lint code
```shell
uv tool run ruff format
uv tool run ruff check --fix
```

## Run in MCP inspector
[Inspector quickstart](https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector#quickstart)
```shell
npx @modelcontextprotocol/inspector

uv run hw-mcp
# an alternative
uv run python -m src.hw_mcp.main
```

## Run in Qwen
```shell
qwen mcp approve hw-mcp
qwen -y -p 'Call the ohms_law tool from hw-mcp with current=1.5 and resistance=10'
# an alternative
qwen mcp add -s project -t stdio hw-mcp uv -- --directory /Users/me/hardware-experiments/hw-mcp run hw-mcp
```
