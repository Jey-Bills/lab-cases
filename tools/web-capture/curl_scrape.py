import datetime as dt
import hashlib
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

TARGET = os.environ.get("TARGET_URL", "https://www.betpawa.gh")
OUT = pathlib.Path(os.environ.get("OUT_DIR", "out/fallback-curl")).resolve()
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
SENSITIVE_HEADER = re.compile(r"cookie|authorization|token|session", re.I)
SCRIPT_SRC = re.compile(r"<script[^>]+src=[\"']([^\"']+)[\"']", re.I)
SENSITIVE_HTML = re.compile(r"((?:token|session|secret|password|msisdn|email)[\"']?\s*[:=]\s*[\"'])[^\"']+", re.I)


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-GB,en;q=0.9", "Accept": "*/*"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            headers = {k: ("[REDACTED]" if SENSITIVE_HEADER.search(k) else v) for k, v in r.headers.items()}
            return r.status, r.geturl(), headers, r.read()
    except urllib.error.HTTPError as e:
        headers = {k: ("[REDACTED]" if SENSITIVE_HEADER.search(k) else v) for k, v in e.headers.items()}
        return e.code, url, headers, e.read()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "scripts").mkdir(exist_ok=True)
    started = now()
    status, final, headers, body = fetch(TARGET)
    html = body.decode("utf-8", errors="replace")
    html_clean = SENSITIVE_HTML.sub(lambda m: m.group(1) + "[REDACTED]", html)
    (OUT / "page.html").write_text(html_clean, encoding="utf-8")
    (OUT / "page-headers.json").write_text(json.dumps(headers, indent=1), encoding="utf-8")
    blocked = status in (403, 429, 503) or bool(re.search(r"just a moment|cf-chl|captcha", html, re.I))
    srcs = []
    for raw in SCRIPT_SRC.findall(html):
        absolute = urllib.parse.urljoin(final, raw)
        if absolute not in srcs:
            srcs.append(absolute)
    scripts = []
    for url in srcs[:300]:
        try:
            s_status, s_final, s_headers, s_body = fetch(url)
        except Exception as e:
            scripts.append({"src": url, "error": f"{type(e).__name__}: {str(e)[:200]}"})
            continue
        digest = sha(s_body)
        name = f"scripts/{digest}.js"
        (OUT / name).write_bytes(s_body)
        scripts.append(
            {
                "src": urllib.parse.urlsplit(url)._replace(query="").geturl(),
                "status": s_status,
                "bytes": len(s_body),
                "sha256": digest,
                "file": name,
            }
        )
    manifest = {
        "method": "curl-equivalent bundle scrape (urllib, single page load, no JavaScript execution)",
        "target": TARGET,
        "final_url": urllib.parse.urlsplit(final)._replace(query="").geturl(),
        "started": started,
        "ended": now(),
        "http_status": status,
        "blocked": blocked,
        "page_sha256": sha(html_clean.encode("utf-8")),
        "script_sources_found": len(srcs),
        "scripts_saved": sum(1 for s in scripts if "file" in s),
        "scripts": scripts,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(json.dumps({k: manifest[k] for k in ("http_status", "blocked", "script_sources_found", "scripts_saved")}))
    if blocked or status >= 400:
        sys.exit(3)


if __name__ == "__main__":
    main()
