#!/usr/bin/env python3
"""Codeforces API authenticated request client — stdlib only, SHA512 signing.

Usage:
    python cf_api.py user.friends --key KEY --secret SECRET
    python cf_api.py group.isManager groupCode=GROUP handles=alice --key KEY --secret SECRET

This script handles authenticated endpoints (user.friends, group.isManager).
Public endpoints should be called directly via WebFetch on:
    https://codeforces.com/api/{methodName}?{params}
"""

import argparse
import hashlib
import json
import random
import string
import sys
import time
import urllib.error
import urllib.request

CF_API_BASE = "https://codeforces.com/api"


# ---------------------------------------------------------------------------
# API signing
# ---------------------------------------------------------------------------

def generate_rand(length: int = 6) -> str:
    """Random alphanumeric prefix for apiSig (prevents replay)."""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def build_api_sig(method: str, params: dict[str, str], secret: str) -> str:
    """Compute the Codeforces apiSig.

    Algorithm (6 steps):
    1. Generate a 6-char random string ``rand``
    2. Parameters on the URL MUST include ``apiKey`` and ``time`` (seconds)
    3. Sort all parameters lexicographically by key, then by value
    4. Join as ``key1=value1&key2=value2&...`` (no trailing ``&``)
    5. Build signing string: ``rand/methodName?sortedParams#secret``
    6. ``apiSig = rand + sha512Hex(signing_string)``
    """
    rand = generate_rand()

    # Sort by key, then by value (both ascending / lexicographic)
    sorted_items = sorted(params.items(), key=lambda kv: (kv[0], kv[1]))
    query_string = '&'.join(f'{k}={v}' for k, v in sorted_items)

    # Signing payload
    payload = f'{rand}/{method}?{query_string}#{secret}'
    sha512_hex = hashlib.sha512(payload.encode('utf-8')).hexdigest()

    return rand + sha512_hex


# ---------------------------------------------------------------------------
# HTTP client
# ---------------------------------------------------------------------------

def call_api(
    method: str,
    params: dict[str, str] | None = None,
    key: str | None = None,
    secret: str | None = None,
) -> dict:
    """Send a GET request to the Codeforces API.

    If *key* and *secret* are provided, appends ``apiKey``, ``time``, and
    ``apiSig`` for authenticated access.  Returns the parsed JSON response.
    """
    # Copy to avoid mutating the caller's dict
    p = dict(params) if params else {}

    if key and secret:
        p['apiKey'] = key
        p['time'] = str(int(time.time()))
        p['apiSig'] = build_api_sig(method, p, secret)

    query = '&'.join(f'{k}={v}' for k, v in p.items())
    url = f'{CF_API_BASE}/{method}?{query}'

    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            body = resp.read().decode('utf-8')
            return json.loads(body)
    except urllib.error.HTTPError as e:
        return {'status': 'FAILED',
                'comment': f'HTTP {e.code} {e.reason}'}
    except urllib.error.URLError as e:
        return {'status': 'FAILED',
                'comment': f'Network error: {e.reason}'}
    except json.JSONDecodeError:
        return {'status': 'FAILED',
                'comment': 'Response is not valid JSON'}


# ---------------------------------------------------------------------------
# CLI helpers
# ---------------------------------------------------------------------------

def parse_kv_pairs(pairs: list[str]) -> dict[str, str]:
    """Turn ``['k=v', ...]`` into a dict."""
    result: dict[str, str] = {}
    for item in pairs:
        if '=' not in item:
            raise ValueError(
                f"Invalid parameter '{item}' — expected key=value format"
            )
        k, v = item.split('=', 1)
        result[k] = v
    return result


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description='Codeforces API authenticated request client (stdlib-only)',
        epilog='Examples:\n'
               '  python cf_api.py user.friends --key xxx --secret yyy\n'
               '  python cf_api.py group.isManager groupCode=XYZ handles=alice --key xxx --secret yyy',
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        'method',
        help='API method name (e.g. user.friends, group.isManager)',
    )
    parser.add_argument(
        'params', nargs='*', metavar='param=value',
        help='Additional query parameters (e.g. onlyOnline=true)',
    )
    parser.add_argument(
        '--key', required=True,
        help='Codeforces API key (from https://codeforces.com/settings/api)',
    )
    parser.add_argument(
        '--secret', required=True,
        help='Codeforces API secret',
    )

    args = parser.parse_args()

    # Parse param=value pairs
    try:
        extra = parse_kv_pairs(args.params)
    except ValueError as exc:
        print(json.dumps({'status': 'FAILED', 'comment': str(exc)}),
              file=sys.stderr)
        sys.exit(1)

    # Call the API
    result = call_api(args.method, extra, key=args.key, secret=args.secret)

    # Print JSON to stdout
    print(json.dumps(result, ensure_ascii=False, indent=2))

    sys.exit(0 if result.get('status') == 'OK' else 1)


if __name__ == '__main__':
    main()
