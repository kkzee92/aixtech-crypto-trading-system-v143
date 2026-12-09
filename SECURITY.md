# Security Policy (v143)

This is a paper-only research system. No live trading, no real funds, no private keys.

## Reporting
Report issues via GitHub Issues. Do not include secrets.

## Key Practices
- Rotate any demo HMAC/encryption keys immediately in production-like use.
- Never commit secrets.
- Use synthetic data by default.
- Review redaction and validation before any external data.
- Explicit key rotation guidance for HMAC and encryption stubs.
- Expanded redaction patterns including exchange keys and additional address formats.
