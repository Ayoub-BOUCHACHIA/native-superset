# Native Superset

Docker Compose stack for running Apache Superset (with PostgreSQL, Redis, Celery workers, Nginx, and the Superset MCP server) using the official `apache/superset` image.

## Quick Start

1. Configure your environment variables in `.env` (database credentials, `SUPERSET_SECRET_KEY`, and `MCP_JWT_*` settings).
2. Start the stack:
   ```bash
   docker compose up -d
   ```
3. Access Superset at `http://localhost` (via Nginx) or `http://localhost:8088`, and the MCP endpoint at `http://localhost:5008/mcp`.

## Documentation

Full guides are available in the `docs/` directory (and published via GitHub Pages):

- [Production Deployment Guide](./docs/production-deployment.md)
- [Connecting Claude Code to Superset MCP](./docs/claude-code-mcp-setup.md)
