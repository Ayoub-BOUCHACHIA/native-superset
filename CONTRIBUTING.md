# Contributing to Native Superset

Thank you for your interest in contributing to Native Superset. This document outlines the guidelines for submitting issues, documentation improvements, and pull requests.

## Ways to Contribute

- Report bugs or configuration issues by opening a GitHub issue.
- Improve or expand the documentation in `docs/`.
- Submit fixes or enhancements to `docker-compose.yml`, `app/`, or `nginx/`.

## Development Workflow

1. Fork the repository and clone your fork locally.
2. Create a feature branch from `main`:
   ```bash
   git checkout -b feat/short-description
   ```
3. Make your changes and verify them locally:
   - For stack or configuration changes, test with `docker compose config` and `docker compose up -d`.
   - For documentation changes, verify all links and Markdown formatting under `docs/`.
4. Commit your changes with clear, descriptive commit messages (for example, using Conventional Commits such as `feat:`, `fix:`, or `docs:`).
5. Push your branch and open a pull request against `main`.

## Pull Request Guidelines

- Keep pull requests focused on a single topic or change.
- Write all code, comments, commit messages, and documentation in clear English.
- Never commit secrets, `.env` files, live JWT tokens, or credentials. Use placeholders or update `.env.template` when adding new environment variables.
- If you add or modify a guide in `docs/`, make sure it is linked in `docs/index.md` and `README.MD` when appropriate.

## Documentation & GitHub Pages

Documentation lives in the `docs/` directory and is automatically built and deployed to GitHub Pages via `.github/workflows/pages.yml` when changes to `docs/**` are merged into `main`.

## Reporting Security Issues

If you discover a security vulnerability (such as an exposed credential or insecure default configuration), please avoid posting sensitive details in a public issue and contact the repository maintainer directly.
