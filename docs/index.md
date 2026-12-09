---
layout: default
title: Native Superset Documentation
---

# Native Superset Documentation

Documentation for deploying and integrating the Docker-based Apache Superset stack with MCP support.

## Guides

- [Production Deployment Guide](./production-deployment.html) -- Production Docker setup, Nginx reverse proxy with SSL, and PostgreSQL backup strategy.
- [Connecting Claude Code to Superset MCP](./claude-code-mcp-setup.html) -- Generate JWT credentials, configure `.mcp.json`, and verify the Superset MCP connection in Claude Code.
- [Connecting Gemini to Superset MCP](./gemini-mcp-setup.html) -- Configure Gemini CLI (`settings.json` or `gemini mcp add`) with JWT authentication.
- [Connecting ChatGPT to Superset MCP](./chatgpt-mcp-setup.html) -- Expose the MCP endpoint over HTTPS and connect via ChatGPT Connectors or the OpenAI Responses API.
