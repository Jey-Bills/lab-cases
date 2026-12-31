// Versioned separately: bump PRECACHE_VERSION whenever offline-fallback.html
// changes; bumping RUNTIME_VERSION makes every user re-download /_next/static.
const PRECACHE_VERSION = 'v3';
const RUNTIME_VERSION = 'v2';
const PRECACHE_NAME = `offline-shell-${PRECACHE_VERSION}`;
const RUNTIME_NAME = `next-runtime-${RUNTIME_VERSION}`;
const EXPECTED_CACHES = [PRECACHE_NAME, RUNTIME_NAME];
const OFFLINE_FALLBACK = '/offline-fallback.html';
const MAX_RUNTIME_ENTRIES = 1000;
const TRIM_EVERY_N_WRITES = 25;

// Last resort when even the precached fallback is missing (precache failed on a
// flaky install and the network is still down) — beats the browser's raw error.
const MINIMAL_OFFLINE_HTML =
  '<!doctype html><meta charset="utf-8">' +
  '<meta name="viewport" content="width=device-width, initial-scale=1">' +
  "<title>This page couldn't load</title>" +
  '<body style="margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;' +
  'font-family:Roboto,-apple-system,BlinkMacSystemFont,sans-serif;text-align:center;padding:16px">' +
  '<div><h1 style="font-size:18px;margin:0 0 8px">This page couldn\'t load</h1>' +
  '<p style="color:#5b6670;font-size:14px;margin:0 0 16px">Refresh the page to try again.</p>' +
  '<button onclick="location.reload()" style="padding:12px 20px;border:0;border-radius:8px;' +
  'background:#94d500;color:#11161c;font-size:14px;font-weight:700">Refresh page</button></div>';

async function precache() {
  const cache = await caches.open(PRECACHE_NAME);
  // `cache: 'reload'` bypasses the HTTP cache so we store the current file.
  await cache.add(new Request(OFFLINE_FALLBACK, { cache: 'reload' }));
}

self.addEventListener('install', (event) => {
  event.waitUntil(
    (async () => {
      try {
        await precache();
      } catch {
        // Best-effort; never block activation. activate retries, and
        // handleNavigation has an inline last resort, so a failed install
        // can't silently kill the offline UX.
      }
      await self.skipWaiting();
    })(),
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    (async () => {
      await self.clients.claim();
      const cacheNames = await caches.keys();
      await Promise.all(
        cacheNames
          .filter((name) => !EXPECTED_CACHES.includes(name))
          .map((name) => caches.delete(name)),
      );
      // Second precache attempt in case install failed on a transient blip.
      try {
        if (!(await caches.match(OFFLINE_FALLBACK))) await precache();
      } catch {
        // Still best-effort.
      }
    })(),
  );
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === 'navigate') {
    event.respondWith(handleNavigation(request));
    return;
  }

  if (url.pathname.startsWith('/_next/static/')) {
    event.respondWith(cacheFirst(request, url));
  }
});

async function handleNavigation(request) {
  try {
   return await fetch(request);
  } catch {
    // Served in place (no redirect): the URL stays, so refresh just retries it.
    const fallback = await caches.match(OFFLINE_FALLBACK);
    if (!fallback)
      return new Response(MINIMAL_OFFLINE_HTML, {
        headers: { 'Content-Type': 'text/html; charset=utf-8' },
      });
    return fallback;
  }
}

async function cacheFirst(request, url) {
  const cached = await caches.match(request);
  if (cached) return cached;

  try {
    let response = await fetch(request);
    response = await healPoisonedStaticResponse(request, url, response);
    if (response.status === 200) void cacheRuntimeAsset(request, response.clone());
    return response;
  } catch {
    return Response.error();
  }
}

// Self-heal poisoned `immutable` errors (BP-43205): the gateway stamped
// Cache-Control: immutable, max-age=1y on /_next/static/ responses for every
// status, so a transient 404 (or a 5xx during a rollout) got pinned in the
// browser HTTP cache and is replayed even on reload. Retry once with
// cache:'reload' to bypass and overwrite the entry (a 200 heals it); if it's
// still not OK the asset is gone or the CF edge is poisoned too.
async function healPoisonedStaticResponse(request, url, response) {
  if (response.status !== 404 && response.status < 500) return response;

  let healed;
  try {
    healed = await fetch(request, { cache: 'reload' });
  } catch {
    return response; // bypass threw (offline) -> return the original error response
  }

  if (!healed.ok) {
    console.error('[SW] /_next/static heal failed after cache bypass:', url.pathname, healed.status);
  }
  return healed;
}

let writesSinceTrim = 0;

async function cacheRuntimeAsset(request, response) {
  const cache = await caches.open(RUNTIME_NAME);
  await cache.put(request, response);
  if (++writesSinceTrim < TRIM_EVERY_N_WRITES) return;
  writesSinceTrim = 0;
  const keys = await cache.keys();
  // Oldest-first (insertion order) until back under the cap.
  for (let i = 0; i < keys.length - MAX_RUNTIME_ENTRIES; i++) {
    await cache.delete(keys[i]);
  }
}
