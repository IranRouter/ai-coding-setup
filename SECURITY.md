# Security Policy

- Never commit a real `ir-...` API key inside config files (`settings.json`, `opencode.json`, `config.toml`, `config.yaml`) or issues/PRs.
- Always store keys in environment variables or your tool's secret store, and use a dedicated key with a daily budget cap for IDE coding agents.
- Report vulnerabilities privately to `contact@iranrouter.com`.
