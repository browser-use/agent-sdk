#!/bin/bash
# Browser Use Cloud API - Custom Proxy Example
# Direct API access using curl (no SDK required)
#
# This example shows how to create a browser session with a custom proxy
# using the Browser Use Cloud API directly.
#
# Requirements:
# - curl
# - jq (optional, for JSON parsing)
#
# Usage:
#   export BROWSER_USE_API_KEY="your-api-key"
#   export PROXY_HOST="proxy.example.com"
#   export PROXY_PORT="8080"
#   export PROXY_USERNAME="user"      # optional
#   export PROXY_PASSWORD="pass"      # optional
#   ./custom_proxy.sh

set -e

API_BASE="https://api.browser-use.com/api/v3"

: "${BROWSER_USE_API_KEY:?Error: BROWSER_USE_API_KEY environment variable is required}"
: "${PROXY_HOST:?Error: PROXY_HOST environment variable is required}"
: "${PROXY_PORT:?Error: PROXY_PORT environment variable is required}"

# Build the custom proxy JSON
if [ -n "$PROXY_USERNAME" ] && [ -n "$PROXY_PASSWORD" ]; then
    CUSTOM_PROXY=$(cat <<EOF
{
    "host": "$PROXY_HOST",
    "port": $PROXY_PORT,
    "username": "$PROXY_USERNAME",
    "password": "$PROXY_PASSWORD"
}
EOF
)
else
    CUSTOM_PROXY=$(cat <<EOF
{
    "host": "$PROXY_HOST",
    "port": $PROXY_PORT
}
EOF
)
fi

REQUEST_BODY=$(cat <<EOF
{
    "customProxy": $CUSTOM_PROXY,
    "timeout": 60
}
EOF
)

echo "Creating browser session with custom proxy..."
echo "Proxy: $PROXY_HOST:$PROXY_PORT"

RESPONSE=$(curl -s -X POST "$API_BASE/browsers" \
    -H "Content-Type: application/json" \
    -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY" \
    -d "$REQUEST_BODY")

# Check for errors
if echo "$RESPONSE" | grep -q '"detail"'; then
    echo "Error creating session:"
    echo "$RESPONSE" | jq . 2>/dev/null || echo "$RESPONSE"
    exit 1
fi

# Extract session info
SESSION_ID=$(echo "$RESPONSE" | jq -r '.id' 2>/dev/null)
CDP_URL=$(echo "$RESPONSE" | jq -r '.cdpUrl' 2>/dev/null)
LIVE_URL=$(echo "$RESPONSE" | jq -r '.liveUrl' 2>/dev/null)

echo ""
echo "Session created successfully!"
echo "Session ID: $SESSION_ID"
echo "CDP URL: $CDP_URL"
echo "Live URL: $LIVE_URL"
echo ""
echo "Use the CDP URL to connect with Playwright, Puppeteer, or any CDP client."
echo "Use the Live URL to view the browser in real-time."

# Stop the session (cleanup)
stop_session() {
    echo ""
    echo "Stopping session $SESSION_ID..."
    curl -s -X POST "$API_BASE/browsers/$SESSION_ID/stop" \
        -H "X-Browser-Use-API-Key: $BROWSER_USE_API_KEY"
    echo "Session stopped."
}

# Uncomment to auto-stop on script exit:
# trap stop_session EXIT
