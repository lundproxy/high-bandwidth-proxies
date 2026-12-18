"""Use the project gateway for every request, including redirects."""

import os
from pathlib import Path
from urllib.parse import urlsplit

import requests


def proxy_url():
    if Path(__file__).with_name("local_proxy.py").is_file():
        from local_proxy import PROXY_URL

        url = PROXY_URL
    else:
        url = os.getenv("LUNDPROXY_PROXY_URL", "")

    if not url:
        raise SystemExit("Set PROXY_URL in local_proxy.py as shown in the README.")
    try:
        parts = urlsplit(url)
        if (
            parts.scheme not in {"http", "https", "socks5", "socks5h"}
            or not parts.hostname
            or parts.hostname.endswith(".example")
            or not parts.port
            or parts.path not in ("", "/")
            or parts.query
            or parts.fragment
        ):
            raise ValueError
    except ValueError:
        raise SystemExit("Check your assigned proxy scheme, gateway, port and URL encoding.") from None
    return url


def get(url, **options):
    proxy = proxy_url()
    try:
        response = requests.get(
            url, proxies={"http": proxy, "https": proxy}, timeout=(10, 60), **options
        )
    except requests.RequestException as error:
        # A proxy can return 407 during the CONNECT handshake, before the HTTP response.
        if isinstance(error, requests.exceptions.ProxyError) and "Tunnel connection failed: 407" in str(error):
            raise SystemExit("HTTP 407. Check your project credentials or IP allowlist.") from None
        raise SystemExit(f"{type(error).__name__}. Check the gateway and source URL.") from None
    if response.status_code != 200:
        response.close()
        raise SystemExit(f"HTTP {response.status_code}. Expected a complete HTTP 200 response.")
    return response
