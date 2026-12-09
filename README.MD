# Native Superset

A production-ready Docker Compose stack for running [Apache Superset](https://github.com/apache/superset) directly from the official `apache/superset` image, complete with PostgreSQL, Redis, Celery workers, Nginx reverse proxy, and an authenticated Model Context Protocol (MCP) server for AI client integration.

**Documentation:** [https://ayoub-bouchachia.github.io/native-superset/](https://ayoub-bouchachia.github.io/native-superset/)

## Stack Overview

| Service | Image | Purpose | Port |
| --- | --- | --- | --- |
| `superset` | `apache/superset:6.1.0` | Superset web application (Gunicorn) | `8088` |
| `superset-init` | `apache/superset:6.1.0` | One-shot DB migrations, admin setup, and role init | -- |
| `superset-worker` | `apache/superset:6.1.0` | Celery worker for async queries and alerts | -- |
| `superset-worker-beat` | `apache/superset:6.1.0` | Celery Beat scheduler | -- |
| `mcp` | `apache/superset:6.1.0` | Superset MCP server (JWT-authenticated) | `5008` |
| `db` | `postgres:15-alpine` | Metadata database | -- |
| `redis` | `redis:7-alpine` | Cache, rate limiting, and Celery broker | -- |
| `nginx` | `nginx:alpine` | Reverse proxy entry point | `80` |

## Quick Start

1. **Configure environment variables:**
   ```bash
   cp .env.template .env
   ```
   Edit `.env` and replace all `CHANGE_ME_*` placeholders (database password, `SUPERSET_SECRET_KEY`, and `MCP_JWT_SECRET`).
2. **Start the stack:**
   ```bash
   docker compose up -d
   ```
3. **Verify endpoints:**
   - Superset UI: `http://localhost` (via Nginx) or `http://localhost:8088`
   - Superset MCP Server: `http://localhost:5008/mcp`

## Documentation

Browse the full documentation site at [https://ayoub-bouchachia.github.io/native-superset/](https://ayoub-bouchachia.github.io/native-superset/), or read the source guides directly:

- [Production Deployment Guide](./docs/production-deployment.md) -- Server setup, Nginx + Certbot HTTPS, and PostgreSQL backup strategy.
- [Connecting Claude Code to Superset MCP](./docs/claude-code-mcp-setup.md) -- JWT token generation, `.mcp.json` / CLI configuration, and troubleshooting.
- [Connecting Gemini to Superset MCP](./docs/gemini-mcp-setup.md) -- Gemini CLI `settings.json` / `gemini mcp add` configuration and verification.
- [Connecting ChatGPT to Superset MCP](./docs/chatgpt-mcp-setup.md) -- HTTPS reverse proxy setup, ChatGPT Connectors, and OpenAI Responses API integration.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening an issue or pull request.

## References

- Official Apache Superset Repository: [https://github.com/apache/superset](https://github.com/apache/superset)
- Official Docker Hub Image: [https://hub.docker.com/r/apache/superset](https://hub.docker.com/r/apache/superset)
