# Signed webhook validation

AI-assisted standalone Python portfolio example demonstrating HMAC-SHA256 signature verification and basic event validation using synthetic data. Not extracted from AutoSend or NASAQ.

## Run tests

From this directory, with Python 3:

```sh
python -m unittest -v
```

No external dependencies, accounts or API keys are needed.

Six test scenarios are included: valid event, tampering, missing field, non-object JSON, empty secret and invalid JSON.

## Scope

This is a validation component, not a production HTTP server. Production integrations additionally need provider-specific signature formats, request size limits, replay protection, durable deduplication and secret management.

Equivalent local checks passed after publication; the exact repository test suite has not yet been run.
