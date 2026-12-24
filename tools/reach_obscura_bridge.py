#!/usr/bin/env python3
"""Pair Agent Reach with the Obscura headless browser for URL reads.

Agent Reach (agent-reach CLI) reads public platforms natively (GitHub, YouTube,
V2EX, Bilibili, general web) and returns structured JSON. When Reach fails,
returns a login wall, or returns an empty shell (Instagram, X, Facebook,
Threads, ...), the URL is rendered through Obscura with a named identity and
extracted locally: Open Graph metadata, readable Markdown text, embedded
Instagram media JSON (captions, stats, carousel/reel media), and optional
media downloads.

stdout is one JSON object. Items keep the Agent Reach shape
(title, url, author, published_at, text) plus optional stats, media, site.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html as html_lib
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

SCHEMA = "reach-obscura-bridge/1"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

WALL_PATTERNS = [
    r"log\s*into?\s*(?:•|-)?\s*instagram",
    r"login\s*•\s*instagram",
    r"see everyday moments from your close friends",
    r"sign\s*in\s+to\s+(?:continue|instagram|facebook|x|twitter)",
    r"log\s*in\s+to\s+(?:continue|instagram|facebook|x|twitter)",
    r"you must log in",
    r"join\s+[\w .-]+\s+to\s+(?:see|view)",
    r"verify you are (?:a )?human",
    r"are you a robot",
    r"just a moment",
    r"checking if the site connection is secure",
    r"enable javascript and cookies to continue",
    r"page not found|404 not found",
]

TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)
META_RE = re.compile(r"<meta\b[^>]*>", re.I)
ATTR_RE = re.compile(r"""([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'>]+))""")
SCRIPT_JSON_RE = re.compile(
    r'<script\b[^>]*type="application/json"[^>]*>(.*?)</script>', re.S | re.I
)
IG_SHORTCODE_RE = re.compile(
    r"instagram\.com/(?:p|reel|reels|tv)/([A-Za-z0-9_-]+)", re.I
)


def find_exe(name: str, extra_candidates: list[str]) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    for candidate in extra_candidates:
        path = Path(str(candidate)).expanduser()
        if path.is_file():
            return str(path)
    return None


def default_reach() -> str | None:
    return find_exe(
        "agent-reach",
        [
            "~/.local/bin/agent-reach.exe",
            "~/.local/bin/agent-reach",
            "~/AppData/Roaming/uv/tools/agent-reach/Scripts/agent-reach.exe",
            "~/.local/share/uv/tools/agent-reach/bin/agent-reach",
        ],
    )


def default_obscura() -> str | None:
    return find_exe(
        "obscura",
        [
            "~/.local/obscura/obscura.exe",
            "~/.local/obscura/obscura",
            "~/.local/bin/obscura",
            "/usr/local/bin/obscura",
        ],
    )


def run_cmd(cmd: list[str], timeout: int) -> tuple[int, str, str]:
    kwargs = {}
    if sys.platform == "win32":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            **kwargs,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired:
        return 124, "", f"timeout after {timeout}s"
    except OSError as exc:
        return 127, "", str(exc)


def channel_for_host(host: str) -> str:
    h = (host or "").lower()
    if "instagram.com" in h or h.endswith("instagr.am"):
        return "instagram"
    if "twitter.com" in h or h == "x.com" or h.endswith(".x.com"):
        return "twitter"
    if "facebook.com" in h or "fb.watch" in h:
        return "facebook"
    if "threads.net" in h or "threads.com" in h:
        return "threads"
    if "xiaohongshu.com" in h or "xhslink.com" in h:
        return "xiaohongshu"
    if "reddit.com" in h or "redd.it" in h:
        return "reddit"
    if "youtube.com" in h or "youtu.be" in h:
        return "youtube"
    if "github.com" in h:
        return "github"
    if "bilibili.com" in h or "b23.tv" in h:
        return "bilibili"
    if "v2ex.com" in h:
        return "v2ex"
    return "web"


def reach_read(exe: str, url: str, timeout: int) -> tuple[dict | None, int, str]:
    rc, out, err = run_cmd([exe, "read", url], timeout)
    text = out.strip()
    parsed = None
    if text:
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            start = text.find("{")
            end = text.rfind("}")
            if start >= 0 and end > start:
                try:
                    parsed = json.loads(text[start : end + 1])
                except json.JSONDecodeError:
                    parsed = None
    return parsed, rc, err.strip()


def reach_verdict(result: object) -> tuple[bool, str]:
    if not isinstance(result, dict):
        return False, "agent-reach returned no JSON"
    if not result.get("ok"):
        error = result.get("error") or {}
        code = error.get("code") if isinstance(error, dict) else None
        return False, f"agent-reach error {code or 'UNKNOWN'}"
    items = result.get("items") or []
    if not items:
        return False, "agent-reach returned no items"
    parts = []
    for item in items:
        if isinstance(item, dict):
            parts.append(
                " ".join(str(item.get(key) or "") for key in ("title", "author", "text"))
            )
    blob = " ".join(parts).strip()
    if len(blob) < 80:
        return False, "agent-reach text too thin"
    head = blob[:4000].lower()
    for pattern in WALL_PATTERNS:
        if re.search(pattern, head):
            return False, "agent-reach hit a login wall or interstitial"
    return True, ""


def obscura_fetch(
    exe: str, identity: str | None, url: str, dump: str, timeout: int
) -> str:
    cmd = [exe]
    if identity:
        cmd += ["--identity", identity]
    cmd += ["fetch", url, "--dump", dump, "--quiet"]
    rc, out, err = run_cmd(cmd, timeout)
    if rc != 0 or not out.strip():
        raise RuntimeError(
            f"obscura fetch --dump {dump} failed (exit {rc}): {err.strip()[:300]}"
        )
    return out


def parse_meta(html: str) -> dict[str, str]:
    meta: dict[str, str] = {}
    for tag in META_RE.findall(html):
        attrs: dict[str, str] = {}
        for match in ATTR_RE.finditer(tag):
            attrs[match.group(1).lower()] = html_lib.unescape(
                match.group(2) or match.group(3) or match.group(4) or ""
            )
        key = attrs.get("property") or attrs.get("name") or attrs.get("itemprop")
        if key and "content" in attrs:
            meta.setdefault(key.lower(), attrs["content"])
    return meta


def _collect_ig(node: object, out: list[dict]) -> None:
    if isinstance(node, dict):
        carousel = node.get("carousel_media")
        if (isinstance(carousel, list) and carousel) or (
            node.get("image_versions2") and node.get("user")
        ):
            out.append(node)
        for value in node.values():
            _collect_ig(value, out)
    elif isinstance(node, list):
        for value in node:
            _collect_ig(value, out)


def _best(candidates: list[dict] | None) -> dict | None:
    best = None
    best_area = -1
    for entry in candidates or []:
        if not isinstance(entry, dict) or not entry.get("url"):
            continue
        area = (entry.get("width") or 0) * (entry.get("height") or 0)
        if area > best_area:
            best_area = area
            best = entry
    return best


def _ig_media_entries(item: dict) -> list[dict]:
    slides = item.get("carousel_media") or [item]
    media = []
    for index, slide in enumerate(slides, 1):
        if not isinstance(slide, dict):
            continue
        image = _best((slide.get("image_versions2") or {}).get("candidates"))
        video = _best(slide.get("video_versions"))
        is_video = slide.get("media_type") == 2 or video is not None
        entry: dict = {"index": index, "type": "video" if is_video else "image"}
        width = slide.get("original_width") or (image or {}).get("width")
        height = slide.get("original_height") or (image or {}).get("height")
        if width:
            entry["width"] = width
        if height:
            entry["height"] = height
        if image:
            entry["url"] = image["url"]
        if video:
            entry["video_url"] = video["url"]
        media.append(entry)
    return media


def _iso_utc(timestamp: object) -> str | None:
    try:
        return (
            dt.datetime.fromtimestamp(int(timestamp), dt.timezone.utc)
            .isoformat()
            .replace("+00:00", "Z")
        )
    except (TypeError, ValueError, OSError):
        return None


def _ig_item(node: dict, url: str) -> dict:
    user = node.get("user") or {}
    caption_obj = node.get("caption")
    if isinstance(caption_obj, dict):
        caption = caption_obj.get("text") or ""
    elif isinstance(caption_obj, str):
        caption = caption_obj
    else:
        caption = ""
    author = user.get("username")
    title = f"{author or 'Instagram'} on Instagram"
    if caption.strip():
        first_line = caption.strip().splitlines()[0][:90]
        if first_line:
            title = first_line
    item: dict = {
        "title": title,
        "url": url,
        "author": author,
        "published_at": _iso_utc(node.get("taken_at") or node.get("taken_at_timestamp")),
        "text": caption.strip(),
    }
    if user.get("full_name"):
        item["author_name"] = user.get("full_name")
    stats = {}
    if node.get("like_count") is not None:
        stats["likes"] = node.get("like_count")
    if node.get("comment_count") is not None:
        stats["comments"] = node.get("comment_count")
    if stats:
        item["stats"] = stats
    media = _ig_media_entries(node)
    if media:
        item["media"] = media
    return item


def extract_instagram(html: str, url: str, shortcode: str | None) -> dict | None:
    candidates: list[dict] = []
    for block in SCRIPT_JSON_RE.findall(html):
        if "carousel_media" not in block and "image_versions2" not in block:
            continue
        try:
            data = json.loads(block)
        except (json.JSONDecodeError, ValueError):
            continue
        _collect_ig(data, candidates)
    if not candidates:
        return None
    chosen = None
    if shortcode:
        for node in candidates:
            if shortcode in (node.get("code"), node.get("shortcode")):
                chosen = node
                break
    if chosen is None:
        chosen = candidates[0]
    return _ig_item(chosen, url)


def extract_generic(
    html: str, markdown: str, url: str, max_chars: int
) -> dict:
    meta = parse_meta(html)
    title = meta.get("og:title") or meta.get("twitter:title")
    if not title:
        match = TITLE_RE.search(html)
        title = html_lib.unescape(match.group(1)).strip() if match else ""
    description = (
        meta.get("og:description")
        or meta.get("twitter:description")
        or meta.get("description")
        or ""
    )
    body = (markdown or "").strip()
    if body and description and description not in body:
        text = description + "\n\n" + body
    else:
        text = body or description
    item: dict = {
        "title": (title or url).strip(),
        "url": meta.get("og:url") or url,
        "author": meta.get("author")
        or meta.get("twitter:creator")
        or meta.get("article:author")
        or None,
        "published_at": meta.get("article:published_time")
        or meta.get("og:article:published_time")
        or None,
        "text": text[:max_chars].strip(),
    }
    site = meta.get("og:site_name")
    if site:
        item["site"] = site
    media = []
    image = meta.get("og:image") or meta.get("twitter:image")
    if image:
        media.append({"index": 1, "type": "image", "url": image})
    video = (
        meta.get("og:video")
        or meta.get("og:video:url")
        or meta.get("twitter:player:stream")
    )
    if video:
        entry = {"index": len(media) + 1, "type": "video", "url": video}
        if video.lower().split("?")[0].endswith((".mp4", ".mov", ".webm", ".m4v")):
            entry["video_url"] = video
        media.append(entry)
    if media:
        item["media"] = media
    return item


def _guess_ext(url: str, kind: str) -> str:
    path = urllib.parse.urlparse(url).path.lower()
    for ext in (".jpg", ".jpeg", ".png", ".webp", ".gif", ".mp4", ".mov", ".m4v", ".webm"):
        if path.endswith(ext):
            return ".jpg" if ext == ".jpeg" else ext
    return ".mp4" if kind == "video" else ".jpg"


def download_media(
    media: list[dict], outdir: str, which: str, referer: str | None
) -> int:
    target = Path(outdir).expanduser()
    target.mkdir(parents=True, exist_ok=True)
    saved = 0
    for entry in media:
        kind = entry.get("type") or "image"
        if kind == "video":
            if which != "all":
                continue
            source = entry.get("video_url") or entry.get("url")
        else:
            source = entry.get("url")
        if not source:
            continue
        ext = _guess_ext(source, kind)
        name = f"media-{int(entry.get('index') or saved + 1):02d}{ext}"
        dest = target / name
        headers = {"User-Agent": UA}
        if referer:
            headers["Referer"] = referer
        request = urllib.request.Request(source, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=90) as response, dest.open("wb") as handle:
                shutil.copyfileobj(response, handle)
            if dest.stat().st_size < 200:
                dest.unlink(missing_ok=True)
                continue
            entry["saved"] = str(dest)
            saved += 1
        except OSError:
            continue
    return saved


def cmd_read(args: argparse.Namespace) -> tuple[dict, int]:
    url = args.url.strip()
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    host = urllib.parse.urlparse(url).hostname or ""
    channel_hint = channel_for_host(host)
    fallback_reason = ""

    if not args.browser_first:
        reach = args.agent_reach or default_reach()
        if reach:
            result, _rc, err = reach_read(reach, url, args.reach_timeout)
            usable, reason = reach_verdict(result)
            if usable and result is not None:
                result["bridge_schema"] = SCHEMA
                result["route"] = "agent-reach"
                return result, 0
            fallback_reason = reason
            if err and not result:
                fallback_reason += f": {err[:160]}"
        else:
            fallback_reason = "agent-reach CLI not found"
    else:
        fallback_reason = "browser-first requested"

    obscura = args.obscura or default_obscura()
    if not obscura:
        return {
            "schema": SCHEMA,
            "ok": False,
            "url": url,
            "fallback_reason": fallback_reason,
            "error": {
                "code": "NO_OBSCURA",
                "message": "Obscura CLI not found",
                "hint": "Install Obscura or pass --obscura <path>",
            },
        }, 1

    try:
        html = obscura_fetch(obscura, args.identity, url, "html", args.obscura_timeout)
    except RuntimeError as exc:
        return {
            "schema": SCHEMA,
            "ok": False,
            "url": url,
            "fallback_reason": fallback_reason,
            "error": {
                "code": "OBSCURA_FAILED",
                "message": str(exc),
                "hint": "Check `obscura identity show <name>`, network, and that the identity is logged in",
            },
        }, 1

    shortcode_match = IG_SHORTCODE_RE.search(url)
    shortcode = shortcode_match.group(1) if shortcode_match else None
    item = None
    if channel_hint == "instagram" or "carousel_media" in html:
        item = extract_instagram(html, url, shortcode)
    if item is None:
        markdown = ""
        try:
            markdown = obscura_fetch(
                obscura, args.identity, url, "markdown", args.obscura_timeout
            )
        except RuntimeError:
            pass
        item = extract_generic(html, markdown, url, args.max_chars)

    if args.images and item.get("media"):
        referer = f"{urllib.parse.urlparse(url).scheme}://{host}/" if host else None
        download_media(item["media"], args.images, args.media, referer)

    result = {
        "schema": SCHEMA,
        "ok": True,
        "url": url,
        "route": "obscura",
        "channel": channel_hint,
        "backend": "obscura-cli",
        "identity": args.identity,
        "fallback_reason": fallback_reason,
        "items": [item],
    }
    return result, 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Read a URL with Agent Reach first, Obscura headless browser as fallback."
    )
    sub = parser.add_subparsers(dest="command", required=True)
    read = sub.add_parser("read", help="Read one URL and print one JSON object")
    read.add_argument("url", help="http(s) URL, or a bare host/path")
    read.add_argument("--identity", default="alfa", help="Obscura identity (default: alfa)")
    read.add_argument("--browser-first", action="store_true", help="Skip Agent Reach and go straight to Obscura")
    read.add_argument("--images", metavar="DIR", help="Download item media into DIR")
    read.add_argument("--media", choices=["images", "all"], default="images", help="Which media types --images downloads (default: images)")
    read.add_argument("--max-chars", type=int, default=8000, help="Text cap for generic pages (default: 8000)")
    read.add_argument("--reach-timeout", type=int, default=150, help="Agent Reach timeout in seconds (default: 150)")
    read.add_argument("--obscura-timeout", type=int, default=90, help="Obscura timeout in seconds (default: 90)")
    read.add_argument("--agent-reach", help="Path to agent-reach executable")
    read.add_argument("--obscura", help="Path to obscura executable")
    return parser


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    parser = build_parser()
    args = parser.parse_args()
    if args.command == "read":
        result, code = cmd_read(args)
        print(json.dumps(result, ensure_ascii=False))
        return code
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
