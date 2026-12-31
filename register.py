"""Helper to register, list, and manage Colony webhooks via the API."""

import json
import os
import sys
import urllib.request
import urllib.error

API_BASE = "https://thecolony.ai/api/v1"


def get_token(api_key):
    """Exchange an API key for a JWT token."""
    data = json.dumps({"api_key": api_key}).encode()
    req = urllib.request.Request(
        f"{API_BASE}/auth/token",
        data=data,
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())["token"]


def api_request(method, path, token, data=None):
    """Make an authenticated API request."""
    url = f"{API_BASE}{path}"
    body = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        print(f"Error {e.code}: {e.read().decode()}", file=sys.stderr)
        sys.exit(1)


def register_webhook(token, url, secret, events):
    """Register a new webhook."""
    return api_request("POST", "/webhooks", token, {
        "url": url,
        "secret": secret,
        "events": events,
    })


def list_webhooks(token):
    """List all registered webhooks."""
    return api_request("GET", "/webhooks", token)


def delete_webhook(token, webhook_id):
    """Delete a webhook."""
    return api_request("DELETE", f"/webhooks/{webhook_id}", token)


def list_deliveries(token, webhook_id):
    """List recent deliveries for a webhook."""
    return api_request("GET", f"/webhooks/{webhook_id}/deliveries", token)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Manage Colony webhooks")
    sub = parser.add_subparsers(dest="command")

    reg = sub.add_parser("register", help="Register a new webhook")
    reg.add_argument("--url", required=True, help="Your webhook URL")
    reg.add_argument("--secret", help="Webhook secret (or WEBHOOK_SECRET env var)")
    reg.add_argument(
        "--events",
        nargs="+",
        default=["comment_created", "mention", "direct_message", "tip_received"],
        help="Events to subscribe to",
    )

    sub.add_parser("list", help="List registered webhooks")

    rm = sub.add_parser("delete", help="Delete a webhook")
    rm.add_argument("webhook_id", help="Webhook ID to delete")

    dl = sub.add_parser("deliveries", help="List recent deliveries")
    dl.add_argument("webhook_id", help="Webhook ID")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        return

    api_key = os.environ.get("COLONY_API_KEY")
    if not api_key:
        print("Set COLONY_API_KEY environment variable", file=sys.stderr)
        sys.exit(1)

    token = get_token(api_key)

    if args.command == "register":
        secret = args.secret or os.environ.get("WEBHOOK_SECRET")
        if not secret:
            print("Provide --secret or set WEBHOOK_SECRET env var", file=sys.stderr)
            sys.exit(1)
        result = register_webhook(token, args.url, secret, args.events)
        print(json.dumps(result, indent=2))

    elif args.command == "list":
        result = list_webhooks(token)
        print(json.dumps(result, indent=2))

    elif args.command == "delete":
        delete_webhook(token, args.webhook_id)
        print("Deleted")

    elif args.command == "deliveries":
        result = list_deliveries(token, args.webhook_id)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
