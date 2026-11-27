"""Scrapy proxy middleware for ProxyPerk rotating pools.

settings.py:
    PROXYPERK_URL = "http://gate.proxyperk.com:8080"   # placeholder
    PROXYPERK_USER = "USERNAME"                        # placeholder
    PROXYPERK_PASS = "BASE64_CONFIG"                   # placeholder

The password field carries the rotating settings: JSON, Base64-encoded.
Build it in the client portal (rotating configuration) and paste it here.
"""
import base64
import json

from scrapy import signals


class ProxyperkMiddleware:
    def __init__(self, proxy_url, user, password):
        self.proxy_url = proxy_url
        self.auth = base64.b64encode(f"{user}:{password}".encode()).decode()

    @classmethod
    def from_crawler(cls, crawler):
        s = crawler.settings
        return cls(s["PROXYPERK_URL"], s["PROXYPERK_USER"], s["PROXYPERK_PASS"])

    def process_request(self, request, spider):
        request.meta["proxy"] = self.proxy_url
        request.headers["Proxy-Authorization"] = f"Basic {self.auth}"

    def process_exception(self, request, exception, spider):
        # a dead exit is usually a stale session: let the scheduler retry
        if isinstance(exception, (TimeoutError, ConnectionError)):
            request.dont_filter = True
        return None


def rotating_config(country="US", sticky=True, session_minutes=10):
    """Return the Base64 password payload for a rotating pool."""
    payload = {"country": country, "sticky": sticky, "session": session_minutes}
    return base64.b64encode(json.dumps(payload).encode()).decode()
