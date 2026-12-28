# AI Notification Summarizer: Alerts to Daily Briefing, Honest Limits

A small Python sketch: ingest a log, JSON or CSV alert file, count exact repeats locally, send the result to a hosted model, and save a Markdown Daily Briefing sorted into Critical Action Required, Warnings and Routine Activity. Read the limits before trusting any briefing it produces.

Write-up with honest limits: https://muhammadrauf.com/ai-notification-summarizer-daily-briefing/

## Honest scope

- Credit: exact repeats collapse locally with a count suffix and first-occurrence order kept, temperature 0.2, three named priority sections, a 12,000 character payload cap, missing key and provider failure both exit with failure, default output filename from the input stem, all verified.
- The documented run command does not start: the package has no main module, verified. Use the module command in Installation below.
- Deduplication is exact-match only. Different percentages, timestamps or casing never group, verified. No timestamp parsing, fingerprinting, time window or 24 hour filter.
- The cap keeps the first 12,000 characters and discards the newest tail. A critical alert at the end of a routine-heavy file never reached the model, verified. No dropped-count warning in the briefing.
- Ingestion surprises: CSV header row becomes an alert, byte order mark survives, quoted commas are flattened away, JSON scalars and null become no alerts, nested JSON becomes Python dictionary text, invalid JSON ends as no alerts found, all verified.
- Any non-JSON, non-CSV file is read as log text, including an environment file, verified. No extension allowlist, size cap, redaction or upload warning. Alert contents are uploaded to a third-party model.
- Alerts are unfenced prompt input. An instruction-bearing alert line reached the prompt verbatim, verified. The reply is unvalidated: no section check, empty reply saved and celebrated, missing reply content exits as an API error, client construction crashes outside the guard, all verified.
- Output handling: existing briefing overwritten silently, output equal to input destroys the source alerts, missing output folder crashes after the model call and loses the briefing, extra arguments ignored, all verified.
- No email, Slack or Discord webhook, schedule or cron integration, despite the daily briefing framing. Local Markdown file and console print only.
- README and licence were empty, now filled, MIT holder Muhammad Rauf. Requirements list pytest as a runtime dependency.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Notification-Summarizer.git
cd AI-Notification-Summarizer
pip install -r requirements.txt
python -m src.summarizer_core alerts.log briefing.md
```

Set OPENAI_API_KEY in the environment or a local .env file. Alert file contents are uploaded to the model provider, so redact secrets and identifiers first and never point it at credential files.

## Testing

Checked 28 December 2026. All five Python files compile. Ingestion and deduplication were exercised directly, briefing generation and the main flow with the model and environment libraries stubbed: exact and near duplicates, JSON list, object, nested, scalar, null and invalid shapes, CSV headers, quoted commas and byte order marks, log stripping, an environment file read as log text, binary and directory inputs, truncation dropping a tail critical alert, an instruction-bearing alert in the prompt, missing key and provider failure exits, client construction failure, empty and missing reply content, default output, silent overwrite, input self-overwrite, missing output folder crash, extra arguments ignored, and the documented package command failing. The single deduplication test function passes when run directly. Existing test suite not run as a suite, pytest, the model library and the environment library are not installed. No live model call, no real log file touched.

## Build order

1. Add a main module, fix the usage line, move pytest out of runtime requirements.
2. Fingerprint repetitive alerts with count, first seen and last seen, plus a real time window.
3. Rank by severity, count and recency before any cap, keep the newest, report dropped material.
4. Fix ingestion shapes, allowlist extensions, cap size, redact before upload.
5. Fence alerts as untrusted data, validate briefing sections, reject empty replies.
6. Stamp provenance into the briefing and guard the output path with atomic writes.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
