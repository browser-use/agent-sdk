"""
Browser Use Cloud API - Custom Proxy Example
Direct API access using requests (no SDK required)

This example shows how to create a browser session with a custom proxy
using the Browser Use Cloud API directly.

Usage:
    export BROWSER_USE_API_KEY="your-api-key"
    export PROXY_HOST="proxy.example.com"
    export PROXY_PORT="8080"
    export PROXY_USERNAME="user"      # optional
    export PROXY_PASSWORD="pass"      # optional
    python custom_proxy.py
"""

import os
import requests

API_BASE = "https://api.browser-use.com/api/v3"


def create_browser_with_custom_proxy(
    host: str,
    port: int,
    username: str | None = None,
    password: str | None = None,
    timeout_minutes: int = 60,
) -> dict:
    """Create a browser session routed through a custom proxy."""
    api_key = os.environ.get("BROWSER_USE_API_KEY")
    if not api_key:
        raise ValueError("BROWSER_USE_API_KEY environment variable is required")

    custom_proxy = {"host": host, "port": port}
    if username and password:
        custom_proxy["username"] = username
        custom_proxy["password"] = password

    response = requests.post(
        f"{API_BASE}/browsers",
        headers={
            "Content-Type": "application/json",
            "X-Browser-Use-API-Key": api_key,
        },
        json={
            "customProxy": custom_proxy,
            "timeout": timeout_minutes,
        },
    )
    response.raise_for_status()
    return response.json()


def stop_browser(session_id: str) -> None:
    """Stop a browser session."""
    api_key = os.environ.get("BROWSER_USE_API_KEY")
    requests.post(
        f"{API_BASE}/browsers/{session_id}/stop",
        headers={"X-Browser-Use-API-Key": api_key},
    )


def main():
    host = os.environ.get("PROXY_HOST")
    port = os.environ.get("PROXY_PORT")
    username = os.environ.get("PROXY_USERNAME")
    password = os.environ.get("PROXY_PASSWORD")

    if not host or not port:
        raise ValueError("PROXY_HOST and PROXY_PORT environment variables are required")

    print(f"Creating browser session with custom proxy {host}:{port}...")

    session = create_browser_with_custom_proxy(
        host=host,
        port=int(port),
        username=username,
        password=password,
    )

    print(f"Session ID: {session['id']}")
    print(f"CDP URL: {session['cdpUrl']}")
    print(f"Live URL: {session['liveUrl']}")
    print()
    print("Use the CDP URL to connect with Playwright, Puppeteer, or any CDP client.")
    print("Use the Live URL to view the browser in real-time.")

    # Example: Connect with Playwright
    # from playwright.sync_api import sync_playwright
    # with sync_playwright() as p:
    #     browser = p.chromium.connect_over_cdp(session['cdpUrl'])
    #     page = browser.new_page()
    #     page.goto("https://example.com")


if __name__ == "__main__":
    main()
