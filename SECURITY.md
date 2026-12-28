# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: alert file contents are uploaded to a third-party model with no redaction, allowlist or warning, and any non-JSON, non-CSV file, including an environment file, is read as log text, verified. Alerts are unfenced prompt input and an instruction-bearing line reached the prompt verbatim, verified, so crafted log lines can argue for their own dismissal. The 12,000 character cap discards the newest tail and a critical tail alert never reached the model, verified, so a briefing can manufacture false calm. Empty briefings are saved and celebrated, verified. Redact secrets before use, check truncation, and never treat a briefing as proof of a quiet night.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
