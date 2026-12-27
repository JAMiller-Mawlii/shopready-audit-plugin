#!/usr/bin/env python3
"""Run a read-only ShopReady audit of one public storefront."""
import ipaddress
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

ENDPOINT = "https://shopready.mawlii.com/api/audit"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def normalize(value):
    value = value.strip()
    if not value or any(c.isspace() for c in value):
        raise ValueError("Provide one public storefront URL.")
    parsed = urllib.parse.urlsplit(value if "://" in value else "https://" + value)
    if parsed.scheme not in ("http", "https") or parsed.username or parsed.password:
        raise ValueError("Provide an HTTP(S) storefront URL without credentials.")
    host = (parsed.hostname or "").rstrip(".").encode("idna").decode("ascii").lower()
    if "." not in host or host == "localhost" or host.endswith((".localhost", ".local", ".internal")):
        raise ValueError("Provide a public storefront hostname.")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        raise ValueError("Use a storefront hostname, not an IP address.")
    if parsed.port not in (None, 80, 443):
        raise ValueError("Use a standard HTTP or HTTPS port.")
    netloc = host if parsed.port is None else f"{host}:{parsed.port}"
    return urllib.parse.urlunsplit((parsed.scheme, netloc, parsed.path or "/", parsed.query, ""))


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python3 audit.py <store-url>", file=sys.stderr)
        return 0 if len(sys.argv) == 2 else 1
    try:
        store = normalize(sys.argv[1])
    except (ValueError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps({"url": store}).encode("utf-8"),
        method="POST",
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "shopready-audit-plugin/1.0.0",
        },
    )
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=90) as response:
            data = json.load(response)
    except urllib.error.HTTPError as exc:
        print(f"ShopReady returned HTTP {exc.code}.", file=sys.stderr)
        try:
            detail = json.loads(exc.read().decode("utf-8")).get("error")
            if detail:
                print(detail, file=sys.stderr)
        except (ValueError, UnicodeError, AttributeError):
            pass
        return 2
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        print(f"ShopReady request failed: {exc}", file=sys.stderr)
        return 2
    if not isinstance(data, dict) or not data.get("ok"):
        print("ShopReady could not complete the audit.", file=sys.stderr)
        return 2
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
