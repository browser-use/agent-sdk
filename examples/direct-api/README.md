# Browser Use Cloud API - Direct Access Examples

Examples for calling the [Browser Use Cloud API](https://docs.browser-use.com/cloud/api-v3) directly without using an SDK.

## Custom Proxy

Create browser sessions routed through your own HTTP or SOCKS5 proxy server. Requires a Custom Enterprise plan.

### Environment Variables

All examples use these environment variables:

| Variable | Required | Description |
|----------|----------|-------------|
| `BROWSER_USE_API_KEY` | Yes | Your Browser Use API key |
| `PROXY_HOST` | Yes | Proxy server hostname |
| `PROXY_PORT` | Yes | Proxy server port |
| `PROXY_USERNAME` | No | Proxy authentication username |
| `PROXY_PASSWORD` | No | Proxy authentication password |

### curl / Bash

```bash
export BROWSER_USE_API_KEY="your-api-key"
export PROXY_HOST="proxy.example.com"
export PROXY_PORT="8080"
./custom_proxy.sh
```

### Python (requests)

```bash
pip install requests
export BROWSER_USE_API_KEY="your-api-key"
export PROXY_HOST="proxy.example.com"
export PROXY_PORT="8080"
python custom_proxy.py
```

### TypeScript / Node.js

```bash
export BROWSER_USE_API_KEY="your-api-key"
export PROXY_HOST="proxy.example.com"
export PROXY_PORT="8080"
npx tsx custom_proxy.ts
```

## API Reference

- [Create Browser Session](https://docs.browser-use.com/cloud/api-v3/browsers/create-browser-session)
- [Custom Proxy Documentation](https://docs.browser-use.com/cloud/browser/proxies#custom-proxy)

## Response

All examples return:

```json
{
  "id": "session-uuid",
  "status": "active",
  "cdpUrl": "wss://...",
  "liveUrl": "https://..."
}
```

- **cdpUrl**: Chrome DevTools Protocol URL for connecting Playwright, Puppeteer, or any CDP client
- **liveUrl**: URL to view the browser session in real-time
