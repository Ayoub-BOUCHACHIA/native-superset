---
layout: default
title: Connecting ChatGPT to Superset MCP
---

# Connecting ChatGPT to Superset MCP

This guide explains how to connect ChatGPT (and the OpenAI Responses API) to the Apache Superset Model Context Protocol (MCP) server running in this stack.

## Prerequisites

- The Superset stack running with `docker compose up -d`
- The `mcp` service healthy on port `5008`
- A ChatGPT plan that supports MCP Connectors (Developer Mode) or OpenAI API access
- A publicly reachable HTTPS URL for the MCP server (required by ChatGPT's cloud service)

## 1. Expose the MCP Endpoint over HTTPS

Unlike local CLI clients, ChatGPT connects from OpenAI's servers and cannot reach `http://localhost:5008/mcp` directly.

### Production (Nginx + SSL)

Add a location block to your HTTPS Nginx server configuration (see [Production Deployment Guide](./production-deployment.html)):

```nginx
location /mcp {
    proxy_pass http://127.0.0.1:5008/mcp;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_buffering off;
    proxy_read_timeout 300s;
}
```

Your MCP URL will be `https://superset.yourcompany.com/mcp`.

### Local Testing (Temporary Tunnel)

For quick local testing, you can expose port `5008` with a tunnel such as Cloudflare Tunnel or ngrok:

```bash
cloudflared tunnel --url http://localhost:5008
```

Append `/mcp` to the generated HTTPS URL (for example, `https://<random-subdomain>.trycloudflare.com/mcp`).

## 2. Generate a JWT Authentication Token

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

Copy the generated token.

## 3. Connect in ChatGPT

### Option A: ChatGPT Web / Desktop (MCP Connector)

1. Open ChatGPT **Settings > Connectors** (or **Apps & Connectors**).
2. Under **Advanced settings**, enable **Developer mode**.
3. Click **Create** to add a new custom MCP connector:
   - **Name:** `Superset`
   - **MCP Server URL:** `https://superset.yourcompany.com/mcp`
   - **Authentication:** Select **Bearer Token** / **Custom Headers** and pass:
     ```text
     Authorization: Bearer YOUR_COPIED_TOKEN_HERE
     ```
4. Save the connector and enable it in a new chat under the tools menu.

### Option B: OpenAI Responses API

You can also connect programmatically using the `mcp` tool type in the OpenAI Responses API:

```python
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model="gpt-4.1",
    tools=[
        {
            "type": "mcp",
            "server_label": "superset",
            "server_url": "https://superset.yourcompany.com/mcp",
            "headers": {
                "Authorization": "Bearer YOUR_COPIED_TOKEN_HERE"
            },
            "require_approval": "never",
        }
    ],
    input="List the available dashboards in Superset.",
)

print(response.output_text)
```

## 4. Verify the Connection

In a ChatGPT conversation with the Superset connector enabled, ask:

- *"What dashboards do I have in Superset?"*
- *"List the available datasets and charts."*

## Troubleshooting

### Connection Timeout or Unreachable Server

- Verify that `https://superset.yourcompany.com/mcp` is reachable from outside your network.
- Confirm that `proxy_buffering off;` is set in Nginx so streaming MCP responses are not stalled.

### 401 Unauthorized

- Confirm the token was generated with the same `MCP_JWT_SECRET`, `MCP_JWT_ISSUER`, and `MCP_JWT_AUDIENCE` configured in `.env`.
- Ensure the `Authorization` header starts with `Bearer ` followed by a single space and the token.
