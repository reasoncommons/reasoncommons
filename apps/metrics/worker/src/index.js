// Skill-fetch counter for reasoncommons.com/raw/*.
//
// Serves files under skills/ from the GitHub repository's main branch, so the
// no-install "try it" prompt can point at a URL we can count. Counts every GET
// per day, path and agent family in KV (counts are not people: bots and link
// previews count too). Stores no IP address, cookie or full
// user agent. See docs/metrics/README.md.

const REPO_RAW = "https://raw.githubusercontent.com/reasoncommons/reasoncommons/main/";
const PREFIX = "/raw/";
const ALLOWED = /^skills\/([\w.-]+\/)*[\w.-]+$/;
const KEEP_SECONDS = 90 * 86400; // the weekly snapshot keeps the history in Git
const STATS_CACHE_SECONDS = 3600; // limits KV list calls on the public stats URL

// Order matters: first match wins.
const AGENTS = [
  ["claude", /claude|anthropic/i],
  ["chatgpt", /chatgpt|openai|gptbot/i],
  ["gemini", /gemini|google/i],
  ["perplexity", /perplexity/i],
  ["copilot", /copilot|bingbot|microsoft/i],
  ["curl", /^curl\//i],
  ["wget", /^wget\//i],
  ["python", /python|aiohttp|httpx/i],
  ["node", /node|undici|axios|got\b/i],
  ["browser", /mozilla/i],
];

export function agentFamily(ua) {
  if (!ua) return "none";
  for (const [name, re] of AGENTS) if (re.test(ua)) return name;
  return "other";
}

async function count(env, path, agent) {
  const day = new Date().toISOString().slice(0, 10);
  const key = `c:${day}:${path}:${agent}`;
  // Read-modify-write: concurrent hits can lose an increment. Fine at our volume.
  const { metadata } = await env.COUNTS.getWithMetadata(key);
  const n = ((metadata && metadata.count) || 0) + 1;
  await env.COUNTS.put(key, "", { metadata: { count: n }, expirationTtl: KEEP_SECONDS });
}

async function stats(request, env, ctx) {
  const cache = caches.default;
  const hit = await cache.match(request);
  if (hit) return hit;
  const rows = [];
  let cursor;
  do {
    const page = await env.COUNTS.list({ prefix: "c:", cursor });
    for (const k of page.keys) {
      const [, date, ...rest] = k.name.split(":");
      const agent = rest.pop();
      rows.push({ date, path: rest.join(":"), agent, count: (k.metadata && k.metadata.count) || 0 });
    }
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  const resp = new Response(JSON.stringify({ rows }, null, 1), {
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": `public, max-age=${STATS_CACHE_SECONDS}` },
  });
  ctx.waitUntil(cache.put(request, resp.clone()));
  return resp;
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (!url.pathname.startsWith(PREFIX)) return new Response("Not found", { status: 404 });
    let path;
    try {
      path = decodeURIComponent(url.pathname.slice(PREFIX.length));
    } catch {
      return new Response("Not found", { status: 404 });
    }
    if (path === "_stats.json") return stats(request, env, ctx);
    if (!["GET", "HEAD"].includes(request.method)) return new Response("Method not allowed", { status: 405 });
    if (!ALLOWED.test(path) || path.includes("..")) return new Response("Not found", { status: 404 });

    const upstream = await fetch(REPO_RAW + path, { cf: { cacheTtl: 300, cacheEverything: true } });
    if (!upstream.ok) return new Response("Not found", { status: 404 });

    if (request.method === "GET") {
      ctx.waitUntil(count(env, path, agentFamily(request.headers.get("user-agent"))).catch((e) => console.error("count failed", e)));
    }
    const type = path.endsWith(".md") ? "text/markdown; charset=utf-8" : "text/plain; charset=utf-8";
    return new Response(request.method === "HEAD" ? null : upstream.body, {
      headers: {
        "content-type": type,
        "x-content-type-options": "nosniff",
        "cache-control": "public, max-age=300",
        "access-control-allow-origin": "*",
      },
    });
  },
};
