---
layout: default
title: Connecting Claude Code to Superset MCP
---

# Connecting Claude Code to Superset MCP

This guide explains how to authenticate and connect [Claude Code](https://docs.anthropic.com/en/docs/claude-code) to the Apache Superset Model Context Protocol (MCP) server running in this stack.

## Prerequisites

- Docker and Docker Compose installed and running
- The Superset stack started with `docker compose up -d`
- The `mcp` service healthy and listening on `http://localhost:5008/mcp`
- Claude Code CLI installed (`claude`)
- Environment variables configured in `.env` (`MCP_JWT_SECRET`, `MCP_JWT_ISSUER`, `MCP_JWT_AUDIENCE`)

You can verify that the MCP container is running with:

```bash
docker compose ps mcp
```

## 1. Generate a JWT Authentication Token

The Superset MCP server is configured with JWT authentication (`MCP_AUTH_ENABLED = True` using `HS256` in `app/superset_config.py`).

### Option A: Run inside the MCP container (recommended)

This avoids installing `pyjwt` on your host machine and automatically uses the container's environment variables:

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

### Option B: Run locally on your host machine

Install `pyjwt` and run the same snippet with the JWT environment variables from `.env` exported:

```bash
pip install pyjwt
export MCP_JWT_SECRET="your-secret"
export MCP_JWT_ISSUER="your-issuer"
export MCP_JWT_AUDIENCE="your-audience"
python -c '
import os, time, jwt

payload = {
    "sub": "admin",
    "iss": os.environ["MCP_JWT_ISSUER"],
    "aud": os.environ["MCP_JWT_AUDIENCE"],
    "iat": int(time.time()),
    "exp": int(time.time()) + (3600 * 24 * 30),
}
print(jwt.encode(payload, os.environ["MCP_JWT_SECRET"], algorithm="HS256"))
'
```

Copy the generated JWT string printed to stdout.

## 2. Configure Claude Code

You can register the Superset MCP server either by editing `.mcp.json` directly or by using the Claude Code CLI.

### Option A: Project `.mcp.json` file

Create or update `.mcp.json` in the root directory of your project:

```json
{
  "mcpServers": {
    "superset": {
      "type": "http",
      "url": "http://localhost:5008/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_COPIED_TOKEN_HERE"
      }
    }
  }
}
```

Replace `YOUR_COPIED_TOKEN_HERE` with the token from Step 1.

> **Security note:** Do not commit `.mcp.json` containing a live bearer token to version control. Add `.mcp.json` to `.gitignore` or use environment variable interpolation if your setup supports it.

### Option B: Claude Code CLI

Register the server directly from the terminal:

```bash
claude mcp add --transport http superset http://localhost:5008/mcp \
  --header "Authorization: Bearer YOUR_COPIED_TOKEN_HERE"
```

## 3. Verify the Connection

Start Claude Code in your project directory:

```bash
claude
```

Check that the `superset` MCP server is connected by running `/mcp` inside Claude Code, or by asking:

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

### Token Rotation

The snippet above sets a 30-day token lifetime (`exp`). For shared or production environments, use a shorter expiration window, set a strong random `MCP_JWT_SECRET` in `.env`, and rotate tokens regularly.
