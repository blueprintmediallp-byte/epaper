#!/usr/bin/env python3
"""Search and download free-licensed music and sound effects from Openverse.

Openverse aggregates openly licensed audio, including Freesound (SFX), Jamendo and
Wikimedia Commons. No API key is needed for light use.

  search:   openverse_audio.py search "door slam" --kind sfx --source freesound --limit 5
  download: openverse_audio.py download <id> --kind sfx

Downloads go to assets/sfx or assets/music and each is logged, with its license and
attribution, in that folder's licenses.md.
"""
import argparse, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path

BASE = os.environ.get("OPENVERSE_BASE_URL", "https://api.openverse.org/v1")
ROOT = Path(__file__).resolve().parents[2]
DEST = {"sfx": ROOT / "assets" / "sfx", "music": ROOT / "assets" / "music"}
CATEGORY = {"sfx": "sound_effect", "music": "music"}
UA = {"User-Agent": "video-workspace-openverse-client/1.0"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers


def search(args):
    params = {"q": args.query, "category": CATEGORY[args.kind], "page_size": args.limit,
              "license_type": args.license_type}
    if args.source:
        params["source"] = args.source
    if args.max_seconds:
        params["duration"] = "short" if args.max_seconds <= 30 else "medium"
    data = json.loads(get(f"{BASE}/audio/?" + urllib.parse.urlencode(params))[0])
    for r in data.get("results", []):
        dur = (r.get("duration") or 0) / 1000
        print(f"{r['id']}  {dur:6.1f}s  {r.get('source','?'):<12} {r['license'].upper()} {r.get('license_version','')}  "
              f"{r['title'][:50]} — {r.get('creator') or 'unknown'}")
    print(f"\n{len(data.get('results', []))} of {data.get('result_count', '?')} results", file=sys.stderr)


def download(args):
    meta = json.loads(get(f"{BASE}/audio/{args.id}/")[0])
    url = meta["url"]
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or f".{meta.get('filetype') or 'mp3'}"
    name = re.sub(r"[^a-z0-9]+", "-", meta["title"].lower()).strip("-")[:60] or args.id
    dest = DEST[args.kind]
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / f"{name}{ext}"
    out.write_bytes(get(url)[0])
    line = (f"- `{out.name}` — \"{meta['title']}\" by {meta.get('creator') or 'unknown'} · "
            f"CC {meta['license'].upper()} {meta.get('license_version','')} · {meta.get('foreign_landing_url') or url}\n")
    with open(dest / "licenses.md", "a") as f:
        f.write(line)
    print(f"saved {out}\n{line}", end="")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query")
    s.add_argument("--kind", choices=DEST, default="sfx"); s.add_argument("--source")
    s.add_argument("--limit", type=int, default=10); s.add_argument("--max-seconds", type=int)
    s.add_argument("--license-type", default="commercial", help="commercial (default), modification, all")
    s.set_defaults(fn=search)
    d = sub.add_parser("download"); d.add_argument("id")
    d.add_argument("--kind", choices=DEST, default="sfx"); d.set_defaults(fn=download)
    a = p.parse_args(); a.fn(a)


if __name__ == "__main__":
    main()
