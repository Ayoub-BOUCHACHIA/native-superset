---
layout: default
title: Connecting Gemini to Superset MCP
---

# Connecting Gemini to Superset MCP

This guide explains how to connect [Gemini CLI](https://github.com/google-gemini/gemini-cli) (and other Gemini MCP clients) to the Apache Superset Model Context Protocol (MCP) server running in this stack.

## Prerequisites

- Docker and Docker Compose installed and running
- The Superset stack started with `docker compose up -d`
- The `mcp` service healthy and listening on `http://localhost:5008/mcp`
- Gemini CLI installed (`gemini`)
- Environment variables configured in `.env` (`MCP_JWT_SECRET`, `MCP_JWT_ISSUER`, `MCP_JWT_AUDIENCE`)

Verify the MCP container is running:

```bash
docker compose ps mcp
```

## 1. Generate a JWT Authentication Token

Generate a signed JWT token inside the `mcp` container:

```bash
docker compose exec mcp python -c '
import os, time, jwt

payload = {
    "sub": "admin",
    "iss": os.environ.get("MCP_JWT_ISSUER", "dev-issuer"),
    "aud": os.environ.get("MCP_JWT_AUDIENCE", "dev-audience"),
    "iat": int(time.time()),
    "exp": int(time.time()) + (3600 * 24 * 30),  # 30 days
}
print(jwt.encode(payload, os.environ["MCP_JWT_SECRET"], algorithm="HS256"))
'
```

Copy the generated JWT string printed to stdout.

## 2. Configure Gemini CLI

You can register the Superset MCP server either by editing `settings.json` or via the Gemini CLI command.

### Option A: `settings.json` file

Create or update `.gemini/settings.json` in your project root (or `~/.gemini/settings.json` for global configuration):

```json
{
  "mcpServers": {
    "superset": {
      "httpUrl": "http://localhost:5008/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_COPIED_TOKEN_HERE"
      }
    }
  }
}
```

Replace `YOUR_COPIED_TOKEN_HERE` with the token from Step 1.

> **Security note:** Do not commit `.gemini/settings.json` containing a live bearer token to version control. Add it to `.gitignore` or use environment variable expansion (`$SUPERSET_MCP_TOKEN`) in the header value.

### Option B: Gemini CLI command

Register the server directly from the terminal:

```bash
gemini mcp add --transport http superset http://localhost:5008/mcp \
  --header "Authorization: Bearer YOUR_COPIED_TOKEN_HERE"
```

## 3. Verify the Connection

Start Gemini CLI in your project directory:

```bash
gemini
```

Run `/mcp` inside Gemini CLI to confirm that the `superset` server is connected and its tools are loaded, then test with:

- *"What dashboards do I have in Superset?"*
- *"List the available charts."*
- *"Show me the datasets configured in Superset."*

## Troubleshooting

### 401 Unauthorized

- Confirm that `MCP_JWT_SECRET`, `MCP_JWT_ISSUER`, and `MCP_JWT_AUDIENCE` used when generating the token match the values loaded by the `mcp` container in `.env`.
- Ensure the `Authorization` header includes the `Bearer ` prefix with a single space before the token.

### Connection Refused on Port 5008

- Check container status and logs:
  ```bash
  docker compose logs -f mcp
  ```
- Verify that `superset-init` completed successfully, as `mcp` depends on it before starting.
