# Security Policy

## Supported versions

OpenSkillBridge is pre-release (mockup and specification stage). Security fixes apply to the `main` branch.

## Reporting a vulnerability

Please do **not** open a public issue for security problems. Contact the maintainer privately (see [SUPPORT.md](SUPPORT.md)) with a description, impact and reproduction steps. You will get an acknowledgement and a fix or mitigation plan before any public disclosure.

## Security principles of this project

- **API keys never touch a project server.** BYOK keys live in the user's browser or self-hosted install. Any change that sends a user key to a project-controlled backend is a security bug.
- **Never commit secrets.** `.env` is git-ignored; `.env.example` contains placeholders only. If you accidentally commit a key, revoke it immediately at the provider, then tell the maintainer so history can be cleaned.
- **CV data is sensitive.** No real CVs in the repository, issues, tests or screenshots. Redact direct identifiers before sending CV text to a cloud model; offer a fully local mode.
- **Connectors must respect source terms.** No scraping that violates a job board's terms of service, no bypassing rate limits or access controls.
- **No automatic applications** and no credential handling for third-party job sites.

See [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md) for the full model.
