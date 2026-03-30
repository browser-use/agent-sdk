/**
 * Browser Use Cloud API - Custom Proxy Example
 * Direct API access using fetch (no SDK required)
 *
 * This example shows how to create a browser session with a custom proxy
 * using the Browser Use Cloud API directly.
 *
 * Usage:
 *   export BROWSER_USE_API_KEY="your-api-key"
 *   export PROXY_HOST="proxy.example.com"
 *   export PROXY_PORT="8080"
 *   export PROXY_USERNAME="user"      // optional
 *   export PROXY_PASSWORD="pass"      // optional
 *   npx tsx custom_proxy.ts
 */

const API_BASE = "https://api.browser-use.com/api/v3";

interface CustomProxy {
  host: string;
  port: number;
  username?: string;
  password?: string;
}

interface BrowserSession {
  id: string;
  status: "active" | "stopped";
  cdpUrl: string | null;
  liveUrl: string | null;
  timeoutAt: string;
  startedAt: string;
}

async function createBrowserWithCustomProxy(
  proxy: CustomProxy,
  timeoutMinutes: number = 60
): Promise<BrowserSession> {
  const apiKey = process.env.BROWSER_USE_API_KEY;
  if (!apiKey) {
    throw new Error("BROWSER_USE_API_KEY environment variable is required");
  }

  const response = await fetch(`${API_BASE}/browsers`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "X-Browser-Use-API-Key": apiKey,
    },
    body: JSON.stringify({
      customProxy: proxy,
      timeout: timeoutMinutes,
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`API error: ${JSON.stringify(error)}`);
  }

  return response.json();
}

async function stopBrowser(sessionId: string): Promise<void> {
  const apiKey = process.env.BROWSER_USE_API_KEY;
  await fetch(`${API_BASE}/browsers/${sessionId}/stop`, {
    method: "POST",
    headers: {
      "X-Browser-Use-API-Key": apiKey!,
    },
  });
}

async function main() {
  const host = process.env.PROXY_HOST;
  const port = process.env.PROXY_PORT;
  const username = process.env.PROXY_USERNAME;
  const password = process.env.PROXY_PASSWORD;

  if (!host || !port) {
    throw new Error(
      "PROXY_HOST and PROXY_PORT environment variables are required"
    );
  }

  console.log(`Creating browser session with custom proxy ${host}:${port}...`);

  const proxy: CustomProxy = {
    host,
    port: parseInt(port, 10),
  };
  if (username && password) {
    proxy.username = username;
    proxy.password = password;
  }

  const session = await createBrowserWithCustomProxy(proxy);

  console.log(`Session ID: ${session.id}`);
  console.log(`CDP URL: ${session.cdpUrl}`);
  console.log(`Live URL: ${session.liveUrl}`);
  console.log();
  console.log(
    "Use the CDP URL to connect with Playwright, Puppeteer, or any CDP client."
  );
  console.log("Use the Live URL to view the browser in real-time.");

  // Example: Connect with Puppeteer
  // import puppeteer from 'puppeteer-core';
  // const browser = await puppeteer.connect({ browserWSEndpoint: session.cdpUrl! });
  // const page = await browser.newPage();
  // await page.goto('https://example.com');
}

main().catch(console.error);
