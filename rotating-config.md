# Rotating configuration

All three rotating pools (residential, mobile, datacenter) share one endpoint.
The settings travel in the **password field** of the proxy URL: a JSON object,
Base64-encoded.

## Build it

```python
import base64, json

settings = {"country": "US", "sticky": True, "session": 10}
password = base64.b64encode(json.dumps(settings).encode()).decode()
url = f"http://USERNAME:{password}@gate.proxyperk.com:8080"
```

## Fields

| Field | Type | Notes |
|---|---|---|
| `country` | ISO-3166 alpha-2 | 200 residential, 35 mobile, 5 datacenter |
| `sticky` | bool | one exit for the session instead of per request |
| `session` | minutes | how long the sticky exit is held |

## Notes

- The portal builds the same string for you; copying it is enough.
- Datacenter is the only trial-eligible rotating pool (1 hour).
- Rotating pools are billed per GB; static and VPN products are unlimited.
