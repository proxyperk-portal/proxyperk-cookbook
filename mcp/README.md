# ProxyPerk MCP server

Connect an MCP client (Claude Desktop, Cursor, VS Code, LangChain) to the ProxyPerk
account API. The agent calls tools in plain language using your own API key. The server
is stateless: no key storage, no logs.

## Endpoint
`https://mcp.proxyperk.com/` - header `API-KEY: psk1-...`

## Config
- Claude Desktop / Cursor: `claude-desktop.json`
- VS Code: `vscode.json`

Get a key from the client portal, then follow the setup guide.

## Tools
- Read: `list_my_ips`, `list_locations`, `get_credentials`, `get_rotation_config`, `usage_stats`
- Dry run: `preview_order`
- Write (need `confirm=true`): `buy_ip`, `set_rotation`

## Setup guide
https://proxyperk.com/mcp/
