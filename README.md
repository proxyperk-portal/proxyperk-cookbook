# ProxyPerk cookbook

Code and configs for the ProxyPerk network: 11 products, 8 protocols.

## Contents

- `socks5.py` — minimal SOCKS5 client with user/pass auth
- `wireguard.conf` — sample client config (placeholders only)
- `scrapy-middleware.py` — Scrapy proxy middleware with sticky sessions
- `rotating-config.md` — how the Base64 JSON password config works

## Notes

- Credentials are placeholders. Never commit real ones.
- Rotating settings travel JSON-encoded and Base64-packed in the proxy password field.
- Examples use public targets only.

## Links

- Docs: https://proxyperk.com/api-documentation/
- Pricing: https://proxyperk.com/pricing/
