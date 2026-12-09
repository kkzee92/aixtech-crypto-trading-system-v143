from crypto_trading.security import redact_secrets

def test_redact():
    text = "sk-abc123def456ghi789jkl012mno345pqr678"
    assert "***" in redact_secrets(text)
    assert "REDACTED" in redact_secrets("api_key=secret123")
