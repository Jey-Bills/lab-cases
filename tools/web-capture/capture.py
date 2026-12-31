import base64
import datetime as dt
import hashlib
import importlib.metadata
import json
import mimetypes
import os
import pathlib
import re
import sys
import time
from urllib.parse import parse_qsl, urlsplit

from playwright.sync_api import sync_playwright

TARGET = os.environ.get("TARGET_URL", "https://www.betpawa.gh")
SECONDS = int(os.environ.get("CAPTURE_SECONDS", "150"))
OUT = pathlib.Path(os.environ.get("OUT_DIR", "out")).resolve()
RAW = pathlib.Path(os.environ.get("RAW_DIR", "/tmp/raw-capture")).resolve()
REDACTED = "[REDACTED]"

SENSITIVE_HEADER = re.compile(r"cookie|authorization|token|session|secret|api-?key|csrf|xsrf|auth", re.I)
SENSITIVE_QUERY = re.compile(r"token|session|secret|key|auth|sid|password|msisdn|phone|email|user|customer|account", re.I)
SENSITIVE_KEY = re.compile(
    r"token|session|secret|password|passwd|msisdn|phone|email|mobile|customer|userid|user_id|"
    r"accountid|account_id|bvn|dob|birth|address|^ip$|ipaddress|ip_address",
    re.I,
)
SENSITIVE_TEXT = re.compile(r"((?:token|session|secret|password|msisdn|email)[\"'\s:=]+)[^,\"'\s}&]+", re.I)
BLOCK_MARKERS = re.compile(r"just a moment|cf-chl|captcha|access denied|attention required", re.I)


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def redact_url(url):
    try:
        parts = urlsplit(url)
        query = "&".join(
            f"{k}={REDACTED if SENSITIVE_QUERY.search(k) else v}"
            for k, v in parse_qsl(parts.query, keep_blank_values=True)
        )
        return f"{parts.scheme}://{parts.netloc}{parts.path}" + (f"?{query}" if query else "")
    except Exception:
        return url


def redact_json(value):
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if SENSITIVE_KEY.search(k) and not isinstance(v, (dict, list)):
                out[k] = REDACTED
            else:
                out[k] = redact_json(v)
        return out
    if isinstance(value, list):
        return [redact_json(v) for v in value]
    return value


def scrub_text(text):
    try:
        return json.dumps(redact_json(json.loads(text)), separators=(",", ":"))
    except Exception:
        return SENSITIVE_TEXT.sub(lambda m: m.group(1) + REDACTED, text)


def redact_headers(headers):
    return [
        {"name": h["name"], "value": REDACTED if SENSITIVE_HEADER.search(h["name"]) else h["value"]}
        for h in headers
    ]


def frame_record(t, direction, url, payload):
    if isinstance(payload, str):
        body = scrub_text(payload)
        return {
            "t": t,
            "dir": direction,
            "url": redact_url(url),
            "kind": "text",
            "bytes": len(payload.encode("utf-8")),
            "sha256": sha(body.encode("utf-8")),
            "text": body[:20000],
        }
    raw = bytes(payload)
    return {"t": t, "dir": direction, "url": redact_url(url), "kind": "binary", "bytes": len(raw), "sha256": sha(raw)}


def guess_ext(mime):
    base = (mime or "").split(";")[0].strip()
    if base in ("application/javascript", "text/javascript"):
        return ".js"
    return mimetypes.guess_extension(base) or ".bin"


def sanitize_har(raw_har_path):
    har = json.loads(pathlib.Path(raw_har_path).read_text(encoding="utf-8"))
    bodies = OUT / "bodies"
    bodies.mkdir(parents=True, exist_ok=True)
    index = []
    hosts = {}
    for entry in har["log"]["entries"]:
        req = entry["request"]
        res = entry["response"]
        host = urlsplit(req["url"]).netloc
        first_party = "betpawa" in host
        req["url"] = redact_url(req["url"])
        req["headers"] = redact_headers(req.get("headers", []))
        req["queryString"] = [
            {"name": q["name"], "value": REDACTED if SENSITIVE_QUERY.search(q["name"]) else q["value"]}
            for q in req.get("queryString", [])
        ]
        req["cookies"] = []
        post = req.get("postData")
        if post and post.get("text"):
            post["text"] = scrub_text(post["text"])
        res["headers"] = redact_headers(res.get("headers", []))
        res["cookies"] = []
        if res.get("redirectURL"):
            res["redirectURL"] = redact_url(res["redirectURL"])
        content = res.get("content", {})
        body_sha = None
        body_file = None
        text = content.get("text")
        if text is not None:
            data = base64.b64decode(text) if content.get("encoding") == "base64" else text.encode("utf-8")
            if "json" in (content.get("mimeType") or "") and data:
                try:
                    data = json.dumps(redact_json(json.loads(data)), separators=(",", ":")).encode("utf-8")
                except Exception:
                    pass
            body_sha = sha(data)
            body_file = f"bodies/{body_sha}{guess_ext(content.get('mimeType'))}"
            target = OUT / body_file
            if not target.exists():
                target.write_bytes(data)
            content.pop("text", None)
            content.pop("encoding", None)
            content["_bodyFile"] = body_file
            content["_bodySha256"] = body_sha
        index.append(
            {
                "started": entry.get("startedDateTime"),
                "method": req["method"],
                "url": req["url"],
                "host": host,
                "first_party": first_party,
                "status": res["status"],
                "mime": content.get("mimeType"),
                "resource_type": entry.get("_resourceType"),
                "bytes": content.get("size", 0),
                "body_file": body_file,
                "body_sha256": body_sha,
                "time_ms": round(entry.get("time", 0), 1),
            }
        )
        stat = hosts.setdefault(host, {"host": host, "first_party": first_party, "requests": 0, "bytes": 0})
        stat["requests"] += 1
        stat["bytes"] += content.get("size", 0) or 0
    (OUT / "capture.har").write_text(json.dumps(har, indent=1), encoding="utf-8")
    (OUT / "responses.jsonl").write_text("\n".join(json.dumps(r) for r in index) + "\n", encoding="utf-8")
    (OUT / "hosts.json").write_text(json.dumps(sorted(hosts.values(), key=lambda h: -h["requests"]), indent=1), encoding="utf-8")
    return len(index), len(hosts)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    RAW.mkdir(parents=True, exist_ok=True)
    (OUT / "snapshots").mkdir(exist_ok=True)
    started = now()
    t0 = time.monotonic()
    ws_frames = []
    snapshots = []
    state = {"http_status": None, "error": None, "blocked": False, "browser": None}

    def snap(page, label):
        try:
            text = page.evaluate("() => document.body ? document.body.innerText : ''")
        except Exception as e:
            text = f"<<snapshot error: {type(e).__name__}>>"
        try:
            title = page.title()
        except Exception:
            title = ""
        n = len(snapshots) + 1
        name = f"snapshots/{n:03d}.txt"
        (OUT / name).write_text(text, encoding="utf-8")
        snapshots.append(
            {
                "n": n,
                "t": now(),
                "elapsed_s": round(time.monotonic() - t0, 1),
                "label": label,
                "url": redact_url(page.url),
                "title": title,
                "text_file": name,
                "text_sha256": sha(text.encode("utf-8")),
                "text_chars": len(text),
            }
        )
        return title + "\n" + text

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        state["browser"] = browser.version
        context = browser.new_context(
            locale="en-GB",
            timezone_id="Africa/Accra",
            viewport={"width": 1366, "height": 900},
            record_har_path=str(RAW / "raw.har"),
            record_har_content="embed",
            record_har_mode="full",
        )
        page = context.new_page()

        def on_ws(ws):
            url = ws.url
            ws.on("framereceived", lambda payload: ws_frames.append(frame_record(now(), "in", url, payload)))
            ws.on("framesent", lambda payload: ws_frames.append(frame_record(now(), "out", url, payload)))

        page.on("websocket", on_ws)

        try:
            response = page.goto(TARGET, wait_until="domcontentloaded", timeout=90000)
            state["http_status"] = response.status if response else None
        except Exception as e:
            state["error"] = f"goto: {type(e).__name__}: {str(e)[:300]}"

        page.wait_for_timeout(8000)
        first = snap(page, "loaded")
        if state["http_status"] in (403, 429, 503) or BLOCK_MARKERS.search(first):
            state["blocked"] = True
        try:
            page.screenshot(path=str(OUT / "screenshot-start.jpg"), type="jpeg", quality=60)
        except Exception:
            pass

        tick = 0
        end = t0 + SECONDS
        while time.monotonic() < end:
            try:
                page.mouse.wheel(0, 400)
            except Exception:
                pass
            page.wait_for_timeout(10000)
            tick += 1
            snap(page, f"tick {tick}")

        try:
            page.screenshot(path=str(OUT / "screenshot-end.jpg"), type="jpeg", quality=60)
        except Exception:
            pass
        final_url = redact_url(page.url)
        context.close()
        browser.close()

    entries, host_count = sanitize_har(RAW / "raw.har")
    (OUT / "websocket-frames.jsonl").write_text("\n".join(json.dumps(f) for f in ws_frames) + ("\n" if ws_frames else ""), encoding="utf-8")
    (OUT / "snapshots.jsonl").write_text("\n".join(json.dumps(s) for s in snapshots) + "\n", encoding="utf-8")
    body_count = sum(1 for _ in (OUT / "bodies").glob("*")) if (OUT / "bodies").exists() else 0
    manifest = {
        "target": TARGET,
        "final_url": final_url,
        "started": started,
        "ended": now(),
        "capture_seconds": SECONDS,
        "http_status": state["http_status"],
        "error": state["error"],
        "blocked": state["blocked"],
        "chromium": state["browser"],
        "playwright": importlib.metadata.version("playwright"),
        "har_entries": entries,
        "distinct_hosts": host_count,
        "body_files": body_count,
        "websocket_frames": len(ws_frames),
        "snapshots": len(snapshots),
        "redaction": {
            "headers": "cookie, set-cookie, authorization, token, session, secret, api-key, csrf, xsrf, auth",
            "query_params": "token, session, secret, key, auth, sid, password, msisdn, phone, email, user, customer, account",
            "json_keys": "token, session, secret, password, msisdn, phone, email, mobile, customer, userid, account id, bvn, dob, birth, address, ip",
            "scope": "HAR headers/cookies/query, JSON response and request bodies, websocket JSON. JavaScript bundles and HTML are stored unmodified.",
        },
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(json.dumps({k: manifest[k] for k in ("http_status", "error", "blocked", "har_entries", "distinct_hosts", "websocket_frames", "snapshots")}))
    if state["error"] or state["blocked"] or entries == 0:
        sys.exit(3)


if __name__ == "__main__":
    main()
